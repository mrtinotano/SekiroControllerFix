// Behaves like the suspected game code: enumerate pads, ask WMI, open the first one, then poll it and XInput.
#define DIRECTINPUT_VERSION 0x0800
#define COBJMACROS
#include <windows.h>
#include <xinput.h>
#include <dinput.h>
#include <stdio.h>
static GUID first; static int pads;
static const GUID wbem = { 0x4590F811, 0x1D3A, 0x11D0, { 0x89, 0x1F, 0, 0xAA, 0, 0x4B, 0x2E, 0x24 } };
static const GUID iwbem = { 0xDC12A687, 0x737F, 0x11CF, { 0x88, 0x4D, 0, 0xAA, 0, 0x4B, 0x2E, 0x24 } };
static BOOL CALLBACK cb(LPCDIDEVICEINSTANCEW d, void *x) { (void)x; if (!pads++) first = d->guidInstance; return DIENUM_CONTINUE; }
int main(void) {
    IDirectInput8W *di; IDirectInputDevice8W *dev; XINPUT_STATE s; void *w = NULL; HRESULT hw, h = 1; DIJOYSTATE2 js; int neutral = -1;
    CoInitializeEx(NULL, 0);
    if (FAILED(DirectInput8Create(GetModuleHandle(NULL), DIRECTINPUT_VERSION, &IID_IDirectInput8W, (void **)&di, NULL))) return 2;
    IDirectInput8_EnumDevices(di, DI8DEVCLASS_GAMECTRL, cb, NULL, DIEDFL_ATTACHEDONLY);
    hw = CoCreateInstance(&wbem, NULL, CLSCTX_INPROC_SERVER, &iwbem, &w);
    if (pads && SUCCEEDED(h = IDirectInput8_CreateDevice(di, &first, &dev, NULL))) {
        DIPROPRANGE r = { { sizeof r, sizeof(DIPROPHEADER), 0, DIPH_DEVICE }, -1000, 1000 };
        IDirectInputDevice8_SetDataFormat(dev, &c_dfDIJoystick2);
        IDirectInputDevice8_SetProperty(dev, DIPROP_RANGE, &r.diph);
        IDirectInputDevice8_Acquire(dev); IDirectInputDevice8_Poll(dev);
        if (SUCCEEDED(IDirectInputDevice8_GetDeviceState(dev, sizeof js, &js))) neutral = js.lX > -50 && js.lX < 50;
    }
    printf("pads=%d phantomFirst=%d neutral=%d wmi=%s xinput0=%lu\n", pads, pads && first.Data1 == 0xFA470001, neutral, SUCCEEDED(hw) ? "ok" : "broken", XInputGetState(0, &s));
    return 0;
}
