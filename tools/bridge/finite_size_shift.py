import numpy as np, json
src=open("tools/bridge/valley_potential.py").read().split("\nout={}\n")[0]
ns={}; exec(src,ns); A=ns['A']; G=ns['G']; Fs=ns['Fs']; slowroll=ns['slowroll']
x=0.3; us=np.linspace(np.log(1.5),np.log(300),60); out={}
S=np.array([Fs(x,u) for u in us]); out['control']=slowroll(us,S,None); print('control',out['control'])
c50=out['control']['N50']
for V in (5,20,40,400):
    t=-2*np.log(V); P1=np.array([A(x,u,t) for u in us]); P2=P1+4/3*np.array([G(x,u,t) for u in us])**2
    d={'t':t,'P1_minus_single_at_y':{f'{np.exp(us[j]):.1f}':float(P1[j]-S[j]) for j in (5,15,25,35,45,55)},'G_at_y':{f'{np.exp(us[j]):.1f}':float(np.sqrt(max(P2[j]-P1[j],0)*3/4)) for j in (5,25,45)}}
    for name,P in (('P1',P1),('P2',P2)):
        r=slowroll(us,P,None)
        if r['N50']: r['shift_ns_50']=r['N50']['n_s']-c50['n_s']; r['shift_r_50_pct']=100*(r['N50']['r']/c50['r']-1)
        d[name]=r
    out[f'V={V}']=d; json.dump(out,open('field_tests/results/d2407_finite_size_shift.json','w'),indent=1,default=float)
    print('V',V,'t',round(t,2)); print('  P1-single',d['P1_minus_single_at_y'])
    for name in ('P1','P2'):
        r=d[name]; print('  ',name,'hump y',round(r['y_hump'],1),'edge' if r['hump_is_at_grid_edge'] else 'INSIDE','Navail',round(r['efolds_available_up_to_just_inside_hump'],1),'N50',r['N50'] and {k:float('%.5g'%v) for k,v in r['N50'].items()},'dns',r.get('shift_ns_50'),'dr%',r.get('shift_r_50_pct'))
