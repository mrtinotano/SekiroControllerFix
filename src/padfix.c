// Sekiro Controller Fix - drop-in xinput1_3.dll for Sekiro: Shadows Die Twice.
// 1. Hides every DirectInput game controller, so no phantom device can take the player's slot.
// 2. Always shows the game one XInput pad (slot 0), fed by whichever real slot is in use.
#define WIN32_LEAN_AND_MEAN
#include <windows.h>
#include <string.h>

// Not used by the game; forwarded so other modules still find them.
#pragma comment(linker, "/export:XInputGetBatteryInformation=xinput1_4.XInputGetBatteryInformation,@7")
#pragma comment(linker, "/export:XInputGetKeystroke=xinput1_4.XInputGetKeystroke,@8")
#pragma warning(disable : 4232) // address of a dllimport function in a static initialiser

typedef struct { WORD buttons; BYTE lt, rt; SHORT lx, ly, rx, ry; } PAD;
typedef struct { DWORD packet; PAD pad; } STATE;
typedef DWORD (WINAPI *GetState_t)(DWORD, STATE *);
typedef DWORD (WINAPI *SetState_t)(DWORD, void *);
typedef DWORD (WINAPI *GetCaps_t)(DWORD, DWORD, void *);
typedef void (WINAPI *Enable_t)(BOOL);

static GetState_t realGetState;
static SetState_t realSetState;
static GetCaps_t realGetCaps;
static Enable_t realEnable;
static ULONGLONG (WINAPI *now)(void) = GetTickCount64;

static SRWLOCK lock = SRWLOCK_INIT;
static BOOL connected[4], scanned;
static DWORD active, probe, packet;
static ULONGLONG lastProbe;
static PAD last;

static int stick(SHORT v) { return v > 12000 || v < -12000; }
static BOOL inUse(const PAD *p) {
    return p->buttons || p->lt > 40 || p->rt > 40 || stick(p->lx) || stick(p->ly) || stick(p->rx) || stick(p->ry);
}

static void loadReal(void) {
    // Not done in DllMain: LoadLibrary is not safe there. Steam Input hooks xinput1_4 as it loads.
    static INIT_ONCE once = INIT_ONCE_STATIC_INIT;
    BOOL pending;
    if (InitOnceBeginInitialize(&once, 0, &pending, NULL) && pending) {
        HMODULE m = realGetState ? NULL : LoadLibraryExW(L"xinput1_4.dll", NULL, LOAD_LIBRARY_SEARCH_SYSTEM32);
        if (m) {
            realSetState = (SetState_t)GetProcAddress(m, "XInputSetState");
            realGetCaps = (GetCaps_t)GetProcAddress(m, "XInputGetCapabilities");
            realEnable = (Enable_t)GetProcAddress(m, "XInputEnable");
            realGetState = (GetState_t)GetProcAddress(m, "XInputGetState");
        }
        InitOnceComplete(&once, 0, NULL);
    }
}

static __forceinline DWORD getState(DWORD slot, STATE *out) {
    STATE s[4];
    DWORD i;
    if (!out || slot > 3) return ERROR_BAD_ARGUMENTS;
    if (slot) return ERROR_DEVICE_NOT_CONNECTED;
    loadReal();
    memset(s, 0, sizeof s);
    AcquireSRWLockExclusive(&lock);
    if (realGetState) {
        // Polling an empty slot is slow, so after the first pass only one is probed every 250 ms.
        BOOL due = now() - lastProbe >= 250;
        if (due) { lastProbe = now(); probe = (probe + 1) & 3; }
        for (i = 0; i < 4; i++)
            if (connected[i] || !scanned || (due && i == probe))
                connected[i] = realGetState(i, &s[i]) == ERROR_SUCCESS;
        scanned = TRUE;
        for (i = 0; i < 4; i++) if (!connected[i]) memset(&s[i], 0, sizeof s[i]);
        // Hand over only when the current pad is idle, so two pads never fight.
        if (!inUse(&s[active].pad))
            for (i = 0; i < 4; i++)
                if (connected[i] && (inUse(&s[i].pad) || !connected[active])) { active = i; break; }
    }
    if (memcmp(&last, &s[active].pad, sizeof last)) { last = s[active].pad; packet++; }
    out->packet = packet;
    out->pad = last;
    ReleaseSRWLockExclusive(&lock);
    return ERROR_SUCCESS; // Neutral pad when none is plugged in: the game never "loses" it.
}

static __forceinline DWORD setState(DWORD slot, void *vibration) {
    if (slot) return ERROR_DEVICE_NOT_CONNECTED;
    loadReal();
    if (realSetState && connected[active]) realSetState(active, vibration);
    return ERROR_SUCCESS;
}

// Steam overwrites the first bytes of whatever this DLL exports and then answers by itself, skipping our code.
// So the game's import table is pointed at the Game* copies, which Steam does not know about. Steam Input still
// works: it also hooks xinput1_4, which we read from. Needs /OPT:NOICF, or the linker merges the copies.
DWORD WINAPI PadGetState(DWORD slot, STATE *out) { return getState(slot, out); }
DWORD WINAPI PadSetState(DWORD slot, void *v) { return setState(slot, v); }
static DWORD WINAPI GameGetState(DWORD slot, STATE *out) { return getState(slot, out); }
static DWORD WINAPI GameSetState(DWORD slot, void *v) { return setState(slot, v); }

DWORD WINAPI PadGetCaps(DWORD slot, DWORD flags, void *caps) {
    BYTE *c = caps;
    if (!caps || slot > 3) return ERROR_BAD_ARGUMENTS;
    if (slot) return ERROR_DEVICE_NOT_CONNECTED;
    loadReal();
    if (realGetCaps && realGetCaps(active, flags, caps) == ERROR_SUCCESS) return ERROR_SUCCESS;
    memset(c, 0, 20);
    c[0] = c[1] = 1;                                // XINPUT_DEVTYPE_GAMEPAD / XINPUT_DEVSUBTYPE_GAMEPAD
    *(WORD *)(c + 4) = 0xF3FF;                      // every button
    memset(c + 6, 0xFF, 14);                        // full range triggers, sticks and motors
    return ERROR_SUCCESS;
}

void WINAPI PadEnable(BOOL on) { loadReal(); if (realEnable) realEnable(on); }

// --- DirectInput: report no game controllers. Keyboard and mouse pass through. ---
typedef BOOL (CALLBACK *EnumCb)(const BYTE *, void *);
typedef HRESULT (WINAPI *EnumDevices_t)(void *, DWORD, EnumCb, void *, DWORD);
typedef HRESULT (WINAPI *DICreate_t)(HINSTANCE, DWORD, const GUID *, void **, void *);
typedef struct { EnumCb cb; void *ctx; } ENUMCTX;

static DICreate_t realDICreate;
static EnumDevices_t realEnum[2]; // [0] ANSI interface, [1] Unicode interface

static BOOL isController(DWORD type) { type &= 0xFF; return type >= 0x14 && type <= 0x18; } // JOYSTICK..1STPERSON

static BOOL CALLBACK filterCb(const BYTE *dev, void *p) {
    ENUMCTX *c = p;
    return isController(*(const DWORD *)(dev + 36)) ? TRUE : c->cb(dev, c->ctx); // DIDEVICEINSTANCE.dwDevType
}
static HRESULT enumFiltered(int w, void *self, DWORD type, EnumCb cb, void *ctx, DWORD flags) {
    ENUMCTX c = { cb, ctx };
    if (type == 4 || isController(type)) return S_OK; // DI8DEVCLASS_GAMECTRL
    return realEnum[w](self, type, cb ? filterCb : cb, &c, flags);
}
static HRESULT WINAPI enumA(void *s, DWORD t, EnumCb c, void *x, DWORD f) { return enumFiltered(0, s, t, c, x, f); }
static HRESULT WINAPI enumW(void *s, DWORD t, EnumCb c, void *x, DWORD f) { return enumFiltered(1, s, t, c, x, f); }

static void *swapPtr(void **slot, void *value) {
    DWORD old;
    void *prev = *slot;
    if (!VirtualProtect(slot, sizeof *slot, PAGE_READWRITE, &old)) return NULL;
    *slot = value;
    VirtualProtect(slot, sizeof *slot, old, &old);
    return prev;
}

static HRESULT WINAPI hookDICreate(HINSTANCE h, DWORD ver, const GUID *iid, void **out, void *outer) {
    HRESULT hr = realDICreate(h, ver, iid, out, outer);
    if (SUCCEEDED(hr) && out && *out && iid && (iid->Data1 == 0xBF798030 || iid->Data1 == 0xBF798031)) {
        int w = iid->Data1 & 1;
        void **slot = *(void ***)*out + 4; // IDirectInput8::EnumDevices
        void *mine = w ? (void *)enumW : (void *)enumA;
        if (*slot != mine) {
            realEnum[w] = (EnumDevices_t)*slot;
            swapPtr(slot, mine);
        }
    }
    return hr;
}

// Imports are already resolved when our DllMain runs, so the game's own table can be redirected here.
// This keeps the dinput8.dll file name free for Mod Engine.
static void *hookGameImport(const char *dll, const char *name, void *mine) { // returns the previous target
    BYTE *b = (BYTE *)GetModuleHandleW(NULL);
    IMAGE_NT_HEADERS *nt = (IMAGE_NT_HEADERS *)(b + ((IMAGE_DOS_HEADER *)b)->e_lfanew);
    DWORD rva = nt->OptionalHeader.DataDirectory[IMAGE_DIRECTORY_ENTRY_IMPORT].VirtualAddress;
    IMAGE_IMPORT_DESCRIPTOR *d = (IMAGE_IMPORT_DESCRIPTOR *)(b + rva);
    if (!rva) return NULL;
    for (; d->Name; d++) {
        IMAGE_THUNK_DATA *n, *f;
        if (lstrcmpiA((char *)b + d->Name, dll) || !d->OriginalFirstThunk) continue;
        n = (IMAGE_THUNK_DATA *)(b + d->OriginalFirstThunk);
        f = (IMAGE_THUNK_DATA *)(b + d->FirstThunk);
        for (; n->u1.AddressOfData; n++, f++)
            if (IS_INTRESOURCE(name) // imported by ordinal, as MAKEINTRESOURCEA(n)
                    ? IMAGE_SNAP_BY_ORDINAL(n->u1.Ordinal) && IMAGE_ORDINAL(n->u1.Ordinal) == (ULONG_PTR)name
                    : !IMAGE_SNAP_BY_ORDINAL(n->u1.Ordinal) &&
                      !strcmp(((IMAGE_IMPORT_BY_NAME *)(b + n->u1.AddressOfData))->Name, name)) {
                return swapPtr((void **)&f->u1.Function, mine);
            }
    }
    return NULL;
}

BOOL WINAPI DllMain(HINSTANCE h, DWORD reason, void *r) {
    (void)r;
    if (reason == DLL_PROCESS_ATTACH) {
        DisableThreadLibraryCalls(h);
        hookGameImport("XINPUT1_3.dll", MAKEINTRESOURCEA(2), (void *)GameGetState);
        hookGameImport("XINPUT1_3.dll", MAKEINTRESOURCEA(3), (void *)GameSetState);
        realDICreate = (DICreate_t)hookGameImport("DINPUT8.dll", "DirectInput8Create", (void *)hookDICreate);
    }
    return TRUE;
}
