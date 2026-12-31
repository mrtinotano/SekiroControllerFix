// Self-check. "test logic" uses fake pads; "test host" imports the real DLL exactly like sekiro.exe does.
#include "padfix.c"
#include <stdio.h>
#define CHECK(x) do { if (!(x)) { printf("FAIL line %d: %s\n", __LINE__, #x); return 1; } } while (0)

static STATE fake[4]; static BOOL plugged[4]; static ULONGLONG t = 1000; static int calls; static DWORD rumbled = 9;
static DWORD WINAPI fGet(DWORD i, STATE *s) { calls++; if (!plugged[i]) return 1167; *s = fake[i]; return 0; }
static DWORD WINAPI fSet(DWORD i, void *v) { (void)v; rumbled = i; return 0; }
static ULONGLONG WINAPI fNow(void) { return t; }
static int seen;
static BOOL CALLBACK countCb(const BYTE *d, void *x) { (void)d; (void)x; seen++; return TRUE; }
static HRESULT WINAPI fEnum(void *s, DWORD type, EnumCb cb, void *x, DWORD f) {
    static const DWORD types[] = { 0x12, 0x13, 0x14, 0x15, 0x10215, 0x18 }; BYTE dev[64] = {0}; int i;
    (void)s; (void)type; (void)f;
    for (i = 0; i < 6; i++) { *(DWORD *)(dev + 36) = types[i]; if (!cb(dev, x)) break; }
    return S_OK;
}

int main(void) {
    STATE s; int i; DWORD p;
    realGetState = fGet; realSetState = fSet; now = fNow;
    CHECK(PadGetState(0, NULL) == ERROR_BAD_ARGUMENTS && PadGetState(7, &s) == ERROR_BAD_ARGUMENTS);
    CHECK(PadGetState(0, &s) == 0 && !inUse(&s.pad));              // nothing plugged: neutral pad, still "connected"
    CHECK(PadGetState(1, &s) == ERROR_DEVICE_NOT_CONNECTED);
    calls = 0; PadGetState(0, &s); CHECK(calls == 0);              // empty slots are throttled
    plugged[2] = TRUE; fake[2].pad.buttons = 0x1000;               // pad plugged in mid-game, slot 2
    for (i = 0; i < 4; i++) { t += 250; PadGetState(0, &s); }
    CHECK(s.pad.buttons == 0x1000 && active == 2);
    PadSetState(0, &s); CHECK(rumbled == 2);
    plugged[0] = TRUE;                                             // idle phantom on slot 0 must not steal it
    for (i = 0; i < 4; i++) { t += 250; PadGetState(0, &s); }
    CHECK(s.pad.buttons == 0x1000);
    fake[2].pad.buttons = 0; PadGetState(0, &s); CHECK(active == 2);
    fake[0].pad.lx = 30000; PadGetState(0, &s); CHECK(active == 0 && s.pad.lx == 30000); // player switches pad
    p = s.packet; PadGetState(0, &s); CHECK(s.packet == p);        // packet only moves on change
    plugged[0] = FALSE; PadGetState(0, &s); CHECK(active == 2 && s.pad.lx == 0 && s.packet != p); // unplug: no stuck stick
    realEnum[1] = fEnum;
    CHECK(enumW(NULL, 4, countCb, NULL, 0) == S_OK && seen == 0);  // no controllers
    CHECK(enumW(NULL, 0, countCb, NULL, 0) == S_OK && seen == 2);  // keyboard and mouse survive
    puts("logic OK");
    return 0;
}
