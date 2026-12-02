"""Cloud side: writes task files. Today: every invertible point of the lead host (point_scan). Usage: python -m r2sys.feeder <queue/in dir>"""
import os, sys, json
from . import algebra as A
LOCK = 'PREREG_C382_ALL_INVERTIBLE_POINTS.md'
def main(out):
    os.makedirs(out, exist_ok=True)
    for k, terms in enumerate(A.enumerate_points()):
        tid = 'point_' + '_'.join(f'{i}{a}{"" if j is None else j}' for i, a, j in terms)
        json.dump(dict(id=tid, kind='point_scan', params=dict(terms=terms), lock=LOCK), open(os.path.join(out, tid + '.json'), 'w'))
        print(tid)
if __name__ == '__main__': main(sys.argv[1])
