// TEST DLL, not for players. Simulates the suspected causes of the Sekiro controller bug and logs what the game does.
// Mode is the first character of padtest_mode.txt, next to this DLL:
//   0 = nothing simulated, no fix   1 = phantom DirectInput pad, no fix
//   2 = WMI broken, no fix          3 = phantom + broken WMI, with the fix
#define DIRECTINPUT_VERSION 0x0800
#define COBJMACROS
#include <windows.h>
#include <dinput.h>
#include <stdio.h>
#include <stdarg.h>
#define DllMain PadFixMain
#include "../src/padfix.c"
#undef DllMain
#pragma warning(disable : 4100) // unused parameters in the fake COM methods

static char mode = '0';
static WCHAR dir[MAX_PATH];
static SRWLOCK logLock = SRWLOCK_INIT;

static void logf_(const char *fmt, ...) {
    WCHAR path[MAX_PATH + 20]; FILE *f; SYSTEMTIME t; va_list a;
    swprintf_s(path, MAX_PATH + 20, L"%lspadtest.log", dir);
    AcquireSRWLockExclusive(&logLock);
    if (!_wfopen_s(&f, path, L"a")) {
        GetLocalTime(&t);
        fprintf(f, "%02d:%02d:%02d.%03d [mode %c] ", t.wHour, t.wMinute, t.wSecond, t.wMilliseconds, mode);
        va_start(a, fmt); vfprintf(f, fmt, a); va_end(a);
        fputc('\n', f); fclose(f);
    }
    ReleaseSRWLockExclusive(&logLock);
}
#define LOG_ONCE(...) do { static LONG once_; if (!InterlockedExchange(&once_, 1)) logf_(__VA_ARGS__); } while (0)

// --- Phantom pad: a vJoy-like idle device that never sends input ---
static const GUID phantomId = { 0xFA470001, 0x1234, 0xBEAD, { 1, 2, 3, 4, 5, 6, 7, 8 } };
static const GUID phantomProduct = { 0xBEAD1234, 0, 0, { 0, 0, 'P', 'I', 'D', 'V', 'I', 'D' } };
#define PHANTOM_TYPE (DI8DEVTYPE_GAMEPAD | (DI8DEVTYPEGAMEPAD_STANDARD << 8) | DIDEVTYPE_HID)
static LONG rmin = 0, rmax = 65535;

static void phantomInfo(DIDEVICEINSTANCEW *d) {
    DWORD size = d->dwSize;
    memset((BYTE *)d + 4, 0, size - 4);
    d->guidInstance = phantomId; d->guidProduct = phantomProduct; d->dwDevType = PHANTOM_TYPE;
    wcscpy_s(d->tszInstanceName, MAX_PATH, L"Phantom pad"); wcscpy_s(d->tszProductName, MAX_PATH, L"Phantom pad");
    if (size >= sizeof(DIDEVICEINSTANCEW)) { d->wUsagePage = 1; d->wUsage = 5; }
}

typedef IDirectInputDevice8W DEV;
static HRESULT WINAPI dQI(DEV *t, REFIID i, void **o) { *o = t; return S_OK; }
static ULONG WINAPI dAddRef(DEV *t) { return 2; }
static ULONG WINAPI dRelease(DEV *t) { LOG_ONCE("phantom: Release"); return 1; } // static object, never freed
static HRESULT WINAPI dCaps(DEV *t, DIDEVCAPS *c) {
    DWORD size = c->dwSize; memset(c, 0, size); c->dwSize = size;
    c->dwFlags = DIDC_ATTACHED; c->dwDevType = PHANTOM_TYPE; c->dwAxes = 4; c->dwButtons = 16; c->dwPOVs = 1;
    return DI_OK;
}
static HRESULT WINAPI dEnumObj(DEV *t, LPDIENUMDEVICEOBJECTSCALLBACKW cb, void *ctx, DWORD flags) {
    static const DWORD axisOfs[4] = { DIJOFS_X, DIJOFS_Y, DIJOFS_Z, DIJOFS_RZ };
    const GUID *axisId[4] = { &GUID_XAxis, &GUID_YAxis, &GUID_ZAxis, &GUID_RzAxis };
    DWORD i;
    for (i = 0; i < 21; i++) {
        DIDEVICEOBJECTINSTANCEW o = { sizeof o };
        if (i < 4) { o.guidType = *axisId[i]; o.dwOfs = axisOfs[i]; o.dwType = DIDFT_ABSAXIS | DIDFT_MAKEINSTANCE(i); }
        else if (i == 4) { o.guidType = GUID_POV; o.dwOfs = DIJOFS_POV(0); o.dwType = DIDFT_POV | DIDFT_MAKEINSTANCE(0); }
        else { o.guidType = GUID_Button; o.dwOfs = DIJOFS_BUTTON(i - 5); o.dwType = DIDFT_PSHBUTTON | DIDFT_MAKEINSTANCE(i - 5); }
        if (flags && !(o.dwType & flags & 0xFF)) continue;
        swprintf_s(o.tszName, MAX_PATH, L"Object %lu", i);
        if (cb(&o, ctx) == DIENUM_STOP) break;
    }
    return DI_OK;
}
static HRESULT WINAPI dGetProp(DEV *t, REFGUID id, DIPROPHEADER *h) {
    if (id == DIPROP_RANGE) { ((DIPROPRANGE *)h)->lMin = rmin; ((DIPROPRANGE *)h)->lMax = rmax; return DI_OK; }
    if (id == DIPROP_VIDPID) { ((DIPROPDWORD *)h)->dwData = phantomProduct.Data1; return DI_OK; }
    return DIERR_UNSUPPORTED;
}
static HRESULT WINAPI dSetProp(DEV *t, REFGUID id, const DIPROPHEADER *h) {
    if (id == DIPROP_RANGE) { rmin = ((const DIPROPRANGE *)h)->lMin; rmax = ((const DIPROPRANGE *)h)->lMax; }
    return DI_OK;
}
static HRESULT WINAPI dAcquire(DEV *t) { LOG_ONCE("phantom: ACQUIRED by the game"); return DI_OK; }
static HRESULT WINAPI dOk(DEV *t) { return DI_OK; }
static HRESULT WINAPI dState(DEV *t, DWORD size, void *out) {
    static LONG n; LONG c = InterlockedIncrement(&n);
    memset(out, 0, size);
    if (size == sizeof(DIJOYSTATE) || size == sizeof(DIJOYSTATE2)) {
        DIJOYSTATE *j = out; int i;
        j->lX = j->lY = j->lZ = j->lRx = j->lRy = j->lRz = (rmin + rmax) / 2;
        for (i = 0; i < 4; i++) j->rgdwPOV[i] = (DWORD)-1;
    }
    if (c == 1 || c == 600) logf_("phantom: GetDeviceState call #%ld (size %lu)", c, size);
    return DI_OK;
}
static HRESULT WINAPI dData(DEV *t, DWORD s, DIDEVICEOBJECTDATA *d, DWORD *n, DWORD f) { LOG_ONCE("phantom: GetDeviceData"); if (n) *n = 0; return DI_OK; }
static HRESULT WINAPI dFormat(DEV *t, const DIDATAFORMAT *f) { logf_("phantom: SetDataFormat size=%lu objects=%lu", f->dwDataSize, f->dwNumObjs); return DI_OK; }
static HRESULT WINAPI dEvent(DEV *t, HANDLE h) { return DI_OK; }
static HRESULT WINAPI dCoop(DEV *t, HWND h, DWORD f) { return DI_OK; }
static HRESULT WINAPI dObjInfo(DEV *t, DIDEVICEOBJECTINSTANCEW *o, DWORD a, DWORD b) { return DIERR_OBJECTNOTFOUND; }
static HRESULT WINAPI dInfo(DEV *t, DIDEVICEINSTANCEW *d) { phantomInfo(d); return DI_OK; }
static HRESULT WINAPI dPanel(DEV *t, HWND h, DWORD f) { return DI_OK; }
static HRESULT WINAPI dInit(DEV *t, HINSTANCE h, DWORD v, REFGUID g) { return DI_OK; }
static HRESULT WINAPI dMkEffect(DEV *t, REFGUID g, const DIEFFECT *e, IDirectInputEffect **o, IUnknown *u) { if (o) *o = NULL; return DIERR_UNSUPPORTED; }
static HRESULT WINAPI dEnumEffects(DEV *t, LPDIENUMEFFECTSCALLBACKW c, void *x, DWORD f) { return DI_OK; }
static HRESULT WINAPI dEffectInfo(DEV *t, DIEFFECTINFOW *e, REFGUID g) { return DIERR_UNSUPPORTED; }
static HRESULT WINAPI dFFState(DEV *t, DWORD *o) { return DIERR_UNSUPPORTED; }
static HRESULT WINAPI dFFCmd(DEV *t, DWORD f) { return DIERR_UNSUPPORTED; }
static HRESULT WINAPI dEnumCreated(DEV *t, LPDIENUMCREATEDEFFECTOBJECTSCALLBACK c, void *x, DWORD f) { return DI_OK; }
static HRESULT WINAPI dEscape(DEV *t, DIEFFESCAPE *e) { return DIERR_UNSUPPORTED; }
static HRESULT WINAPI dSend(DEV *t, DWORD s, const DIDEVICEOBJECTDATA *d, DWORD *n, DWORD f) { return DIERR_UNSUPPORTED; }
static HRESULT WINAPI dEnumFile(DEV *t, LPCWSTR n, LPDIENUMEFFECTSINFILECALLBACK c, void *x, DWORD f) { return DIERR_UNSUPPORTED; }
static HRESULT WINAPI dWriteFile(DEV *t, LPCWSTR n, DWORD c, DIFILEEFFECT *e, DWORD f) { return DIERR_UNSUPPORTED; }
static HRESULT WINAPI dMap(DEV *t, DIACTIONFORMATW *a, LPCWSTR u, DWORD f) { return DIERR_UNSUPPORTED; }
static HRESULT WINAPI dImage(DEV *t, DIDEVICEIMAGEINFOHEADERW *h) { return DIERR_UNSUPPORTED; }
static IDirectInputDevice8WVtbl vtbl = {
    dQI, dAddRef, dRelease, dCaps, dEnumObj, dGetProp, dSetProp, dAcquire, dOk, dState, dData, dFormat, dEvent, dCoop,
    dObjInfo, dInfo, dPanel, dInit, dMkEffect, dEnumEffects, dEffectInfo, dFFState, dFFCmd, dEnumCreated, dEscape, dOk,
    dSend, dEnumFile, dWriteFile, dMap, dMap, dImage };
static DEV phantom = { &vtbl };

// --- DirectInput as the game would see it on an affected PC (sits below the fix) ---
typedef HRESULT (WINAPI *CreateDevice_t)(void *, const GUID *, void **, void *);
static BOOL inEnum; // DirectInput opens every device itself while enumerating; do not log those
static DICreate_t trueDICreate; static EnumDevices_t trueEnum; static CreateDevice_t trueCreateDevice;

static BOOL CALLBACK logCb(const BYTE *raw, void *p) {
    const DIDEVICEINSTANCEW *d = (const void *)raw; ENUMCTX *c = p;
    if (isController(d->dwDevType)) logf_("DirectInput: listed controller '%ls' product=%08lX", d->tszProductName, d->guidProduct.Data1);
    return c->cb(raw, c->ctx);
}
static HRESULT WINAPI reproEnum(void *self, DWORD type, EnumCb cb, void *ctx, DWORD flags) {
    ENUMCTX c = { cb, ctx };
    logf_("DirectInput: EnumDevices type=%lu flags=%lX", type, flags);
    if ((mode == '1' || mode == '3') && (type == DI8DEVCLASS_ALL || type == DI8DEVCLASS_GAMECTRL)) {
        DIDEVICEINSTANCEW d = { sizeof d };
        phantomInfo(&d);
        if (logCb((const BYTE *)&d, &c) == DIENUM_STOP) return DI_OK;
    }
    inEnum = TRUE;
    { HRESULT hr = trueEnum(self, type, logCb, &c, flags); inEnum = FALSE; return hr; }
}
static HRESULT WINAPI reproCreateDevice(void *self, const GUID *id, void **out, void *outer) {
    HRESULT hr;
    if (IsEqualGUID(id, &phantomId)) { logf_("DirectInput: game OPENED the phantom"); *out = &phantom; return DI_OK; }
    hr = trueCreateDevice(self, id, out, outer);
    if (!inEnum) logf_("DirectInput: CreateDevice %08lX -> %08lX", id->Data1, hr);
    return hr;
}
static HRESULT WINAPI reproDICreate(HINSTANCE h, DWORD ver, const GUID *iid, void **out, void *outer) {
    HRESULT hr = trueDICreate(h, ver, iid, out, outer);
    logf_("DirectInput8Create -> %08lX", hr);
    if (SUCCEEDED(hr) && IsEqualGUID(iid, &IID_IDirectInput8W)) {
        void **v = *(void ***)*out;
        if (!trueEnum) {
            trueCreateDevice = (CreateDevice_t)swapPtr(v + 3, (void *)reproCreateDevice);
            trueEnum = (EnumDevices_t)swapPtr(v + 4, (void *)reproEnum);
        }
    }
    return hr;
}

// --- WMI ---
typedef HRESULT (WINAPI *CoCreate_t)(const GUID *, void *, DWORD, const GUID *, void **);
static CoCreate_t trueCoCreate;
static HRESULT WINAPI reproCoCreate(const GUID *cls, void *outer, DWORD ctx, const GUID *iid, void **out) {
    if (cls->Data1 == 0x4590F811) { // CLSID_WbemLocator
        BOOL broken = mode >= '2';
        logf_("WMI: game asks which devices are XInput%s", broken ? " -> simulated failure" : "");
        if (broken) { *out = NULL; return REGDB_E_CLASSNOTREG; }
    }
    return trueCoCreate(cls, outer, ctx, iid, out);
}

// --- XInput ---
// Exported plain passthrough: what the game would get from Microsoft's DLL (Steam hooks this one).
DWORD WINAPI PlainGetState(DWORD slot, STATE *s) { loadReal(); return realGetState(slot, s); }
DWORD WINAPI PlainSetState(DWORD slot, void *v) { loadReal(); return realSetState(slot, v); }

static GetState_t nextGetState; // mode 3: the fix. Other modes: the export above, with Steam's hook on it.
static DWORD WINAPI LogGetState(DWORD slot, STATE *s) {
    static DWORD was[4] = { 9999, 9999, 9999, 9999 }; static LONG pressed[4];
    DWORD r = nextGetState(slot, s);
    if (slot < 4) {
        if (was[slot] != r) { was[slot] = r; logf_("XInput: slot %lu now returns %lu (0=connected, 1167=not)", slot, r); }
        if (!r && s->pad.buttons && !InterlockedExchange(&pressed[slot], 1)) logf_("XInput: game READ a button press on slot %lu", slot);
    }
    return r;
}

BOOL WINAPI DllMain(HINSTANCE h, DWORD reason, void *r) {
    if (reason == DLL_PROCESS_ATTACH) {
        WCHAR path[MAX_PATH + 20]; HANDLE f; DWORD n;
        GetModuleFileNameW(h, dir, MAX_PATH); *(wcsrchr(dir, L'\\') + 1) = 0;
        swprintf_s(path, MAX_PATH + 20, L"%lspadtest_mode.txt", dir);
        f = CreateFileW(path, GENERIC_READ, FILE_SHARE_READ, NULL, OPEN_EXISTING, 0, NULL);
        if (f != INVALID_HANDLE_VALUE) { if (!ReadFile(f, &mode, 1, &n, NULL) || mode < '0' || mode > '3') mode = '0'; CloseHandle(f); }
        logf_("---- start ----");
        if (mode == '3') { PadFixMain(h, reason, r); trueDICreate = realDICreate; realDICreate = reproDICreate; }
        else trueDICreate = (DICreate_t)hookGameImport("DINPUT8.dll", "DirectInput8Create", (void *)reproDICreate);
        nextGetState = (GetState_t)hookGameImport("XINPUT1_3.dll", MAKEINTRESOURCEA(2), (void *)LogGetState);
        trueCoCreate = (CoCreate_t)hookGameImport("ole32.dll", "CoCreateInstance", (void *)reproCoCreate);
    }
    return TRUE;
}
