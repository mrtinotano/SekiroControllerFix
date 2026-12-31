// Imports XINPUT1_3 #2/#3 and DINPUT8 statically, like sekiro.exe, and lists what a game would see.
#define DIRECTINPUT_VERSION 0x0800
#include <windows.h>
#include <xinput.h>
#include <dinput.h>
#include <stdio.h>
static int pads, others;
static BOOL CALLBACK cb(LPCDIDEVICEINSTANCEW d, void *x) {
    int t = d->dwDevType & 0xFF; (void)x;
    if (t >= 0x14 && t <= 0x18) pads++; else others++;
    return DIENUM_CONTINUE;
}
int main(void) {
    WCHAR path[MAX_PATH]; IDirectInput8W *di; XINPUT_STATE s; DWORD i, r;
    GetModuleFileNameW(GetModuleHandleW(L"xinput1_3.dll"), path, MAX_PATH);
    printf("dll: %ls\n", path);
    if (FAILED(DirectInput8Create(GetModuleHandle(NULL), DIRECTINPUT_VERSION, &IID_IDirectInput8W, (void **)&di, NULL))) return 2;
    { HMODULE m; GetModuleHandleExW(6, (LPCWSTR)di->lpVtbl->EnumDevices, &m); GetModuleFileNameW(m, path, MAX_PATH); // 6 = FROM_ADDRESS | UNCHANGED_REFCOUNT
      printf("EnumDevices handled by: %ls\n", wcsrchr(path, L'\\') + 1); }
    di->lpVtbl->EnumDevices(di, DI8DEVCLASS_ALL, cb, NULL, DIEDFL_ATTACHEDONLY);
    printf("DirectInput: %d controllers, %d other devices\n", pads, others);
    { // Do what the Steam overlay does: overwrite the exported function. 0xDEAD must not reach the game.
        static const BYTE stub[] = { 0xB8, 0xAD, 0xDE, 0, 0, 0xC3 }; DWORD old;
        BYTE *e = (BYTE *)GetProcAddress(GetModuleHandleW(L"xinput1_3.dll"), MAKEINTRESOURCEA(2));
        VirtualProtect(e, sizeof stub, PAGE_EXECUTE_READWRITE, &old); memcpy(e, stub, sizeof stub);
        r = XInputGetState(0, &s);
        printf("export hijacked: game gets %s\n", r == 0xDEAD ? "the HIJACKER's answer" : "our answer");
    }
    for (i = 0; i < 4; i++) { r = XInputGetState(i, &s); printf("XInput slot %lu -> %lu\n", i, r); }
    return 0;
}
