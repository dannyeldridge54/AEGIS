"""C82 R1: 467f PS stacks on k=0 copies E17 (U4), E16 (U2L), E18 (U2R): index change acts only via D_a.D_O7 and D_a.sigma(D_a)."""
exec(open('c60_common.py').read())
import sys; sys.path.insert(0, '/home/claude/wheels'); import fold_wheel as fw; assert fw.positive_control()['PASS']
O = lab.index((1, -1))
for r in (17, 16, 18):
    a = cop[(r, 0)]; ap = sig[a]
    print(f'E{r}^0: sigma-image {lab[ap]}, D_a.D_O7 curve zero: {np.allclose(Ke[a, O], 0)}, D_a.D_a\' curve zero: {np.allclose(Ke[a, ap], 0)}')
