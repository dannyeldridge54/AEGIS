exec(open('c60_common.py').read())
ok0, J0 = joint_J_curve([]); print('curves', len(CURVES), 'cone nonempty (no D-terms):', ok0)
# sanity: a toric cone generator interior point passes the curve test
Jt = Jgen.mean(0); print('toric interior point passes curve test:', bool(np.all(CURVE_ROWS @ np.linalg.lstsq(GJ.T, Jt, rcond=None)[0] > 0)))
sets = json.load(open('C60_Ypass_sets.json'))
res = [joint_J_curve([(a, np.array(F)) for a, F in st]) for st in sets]
good = [i for i, (o, J) in enumerate(res) if o]; print('Y-passing sets with D-terms solvable in the curve cone:', len(good), 'of', len(sets))
json.dump(dict(good=good, J={i: res[i][1].tolist() for i in good[:20]}), open('C60_Dterm_curvecone.json', 'w'))
