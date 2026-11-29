import numpy as np, json
src=open("tools/bridge/valley_potential.py").read().split("\nout={}\n")[0]
ns={}; exec(src,ns); A=ns['A']; Fs=ns['Fs']; slowroll=ns['slowroll']
x=0.3; us=np.linspace(np.log(1.5),np.log(300),60); out={}
S=np.array([Fs(x,u) for u in us]); c=slowroll(us,S,None)['N50']; out['control_N50']=c
for V in (1.0,0.3,0.08,0.015):
    t=-2*np.log(V); P=np.array([A(x,u,t) for u in us])
    d={'t':t,'P1':{f'{np.exp(us[j]):.1f}':float(P[j]) for j in range(0,60,5)},'min':[float(np.exp(us[P.argmin()])),float(P.min())],'max':[float(np.exp(us[P.argmax()])),float(P.max())]}
    try:
        r=slowroll(us,P,None)
        if r['N50']: r['shift_ns_50']=r['N50']['n_s']-c['n_s']; r['shift_r_50_pct']=100*(r['N50']['r']/c['r']-1)
        d['slowroll']=r
    except Exception as e: d['slowroll']='could not run: '+repr(e)[:120]
    out[f'V={V}']=d; json.dump(out,open('field_tests/results/d2409_small_torus.json','w'),indent=1,default=float)
    print('V',V,'t',round(t,2),'min',d['min'],'max',d['max']); print('   P1',{k:float('%.4g'%v) for k,v in d['P1'].items()}); print('   ',d['slowroll'])
