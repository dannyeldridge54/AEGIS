"""C250 (PREREG_C250_MS_CONVENTION): one string-scale convention for the whole engine.
Vol = Einstein-frame volume in string units (the LVS closure's V); M_P reduced.
M_s = g_s^{1/4} M_P / sqrt(4 pi Vol)   (Aparicio et al., arXiv:1409.1931 eq. 1.1);  M_KK = M_s / Vol^{1/6}."""
import math
MP = 2.435e18
def MS(Vol, gs): return gs**0.25*MP/math.sqrt(4*math.pi*Vol)
def MKK(Vol, gs): return MS(Vol, gs)/Vol**(1/6)
def VOL_from_MS(Ms, gs): return math.sqrt(gs)*MP*MP/(4*math.pi*Ms*Ms)
def control():   # independent hand evaluation at Vol 1e4, g_s 0.1, and the round trip
    hand = 0.5623413251903491*2.435e18/354.49077018110316
    a = abs(MS(1e4, 0.1)/hand - 1); b = abs(VOL_from_MS(MS(3.3e5, 0.12), 0.12)/3.3e5 - 1)
    return dict(dev=a, roundtrip=b, ok=a < 1e-12 and b < 1e-12)
def MX(Vol, gs): return MS(Vol, gs)*Vol**(1/6)   # C264: winding scale, where running ends for D3 at a singularity (0901.4350)
def VOL_from_MX(Mx, gs): return (gs**0.25*MP/(math.sqrt(4*math.pi)*Mx))**3   # closed form of M_X = Vol^(1/6) MS(Vol, g_s)
def control_mx():   # C264 self-check two ways: closed form vs numeric root; and M_X/M_s = 10^(4/6) at Vol 1e4
    from scipy.optimize import brentq
    Mx, gs = 9.44e15, 0.116; v1 = VOL_from_MX(Mx, gs); v2 = math.exp(brentq(lambda lv: math.log(MX(math.exp(lv), gs)/Mx), 0, 40, xtol=1e-14))
    r = MX(1e4, 0.1)/MS(1e4, 0.1)
    return dict(vol_closed=v1, vol_root=v2, ratio=r, ok=abs(v1/v2 - 1) < 1e-10 and abs(r - 10**(4/6)) < 1e-12)
