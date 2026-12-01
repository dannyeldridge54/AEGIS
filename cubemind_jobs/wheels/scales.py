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
