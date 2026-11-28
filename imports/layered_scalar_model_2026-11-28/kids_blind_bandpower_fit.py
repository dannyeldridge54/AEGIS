#!/usr/bin/env python3
"""Exploratory effective-center GLS fit to the released, blinded KiDS-1000 PeeE bandpowers.

This is NOT the official KiDS likelihood: it treats each released effective ANG as a
point, does not convolve through the official bandpower windows, does not include the
cosmological/IA/photo-z nuisance pipeline, and uses the public Blind C vector. Results
are descriptive only and must not be interpreted as physical cosmological constraints.

Requires numpy, scipy, astropy, matplotlib. Usage:
  python kids_blind_bandpower_fit.py /path/to/bp_KIDS1000_BlindC_....fits
"""
from pathlib import Path
import argparse, json, csv
import numpy as np
from astropy.io import fits
from scipy.optimize import differential_evolution, minimize
import matplotlib.pyplot as plt
plt.rcParams['axes.unicode_minus'] = False

p=argparse.ArgumentParser()
p.add_argument('fits_file', nargs='?', default=str(Path(__file__).parent/'kids_data/KiDS1000_cosmis_shear_data_release/data_fits/bp_KIDS1000_BlindC_with_m_bias_V1.0.0A_ugriZYJHKs_photoz_SG_mask_LF_svn_309c_2Dbins_v2_goldclasses_Flag_SOM_Fid.fits'))
p.add_argument('--q-min',type=float,default=1.1)
p.add_argument('--q-max',type=float,default=5.0)
p.add_argument('--epsilon-max',type=float,default=0.1)
args=p.parse_args(); fits_path=Path(args.fits_file)
OUT=Path(__file__).parent
with fits.open(fits_path) as hdul:
    data=np.array(hdul['PeeE'].data)
    covariance=np.array(hdul['COVMAT'].data,dtype=float)
    offset=len(hdul['PneE'].data)
# FITS extension order is PneE (80 entries), then PeeE (120 entries); use the matching block.
n=len(data)
C=covariance[offset:offset+n,offset:offset+n]
# Symmetric inverse through Cholesky; fail loudly if the published covariance is not PD.
L=np.linalg.cholesky(C)
ells=np.asarray(data['ANG'],dtype=float)
y=np.asarray(data['VALUE'],dtype=float)
pairs=list(dict.fromkeys(zip(data['BIN1'].astype(int),data['BIN2'].astype(int))))
assert n==len(pairs)*8, f'Expected 8 bands per pair, found n={n}, pairs={len(pairs)}'
# x=ln(ell/ell_ref); ell_ref fixes a phase convention only.
ell_ref=300.0
x=np.log(ells/ell_ref)
# GLS whitening: solve L z = vector, so chi2 = ||z||².
yw=np.linalg.solve(L,y)

def design(q,eps,phase):
    F=1.0+eps*np.cos(2*np.pi*x/np.log(q)+phase)
    X=np.zeros((n,2*len(pairs)))
    for pidx in range(len(pairs)):
        sl=slice(pidx*8,(pidx+1)*8)
        X[sl,2*pidx]=F[sl]
        X[sl,2*pidx+1]=x[sl]*F[sl]
    return X

def profile(q,eps,phase):
    X=design(q,eps,phase)
    Xw=np.linalg.solve(L,X)
    coef=np.linalg.lstsq(Xw,yw,rcond=None)[0]
    resid=yw-Xw@coef
    return float(resid@resid),coef,X@coef

# Smooth null: pair-specific affine baseline in log(ell).
chi0,coef0,model0=profile(2.0,0.0,0.0)
# Frequency/phase search with epsilon constrained to the user-supplied model's |eps|<=0.1 target.
def objective(v):
    eps,q,phase=v
    return profile(q,eps,phase)[0]
res=differential_evolution(objective,[(-args.epsilon_max,args.epsilon_max),(args.q_min,args.q_max),(0,2*np.pi)],
    seed=2601,popsize=12,maxiter=250,tol=1e-7,polish=True,workers=1,updating='immediate')
eps_hat,q_hat,phase_hat=map(float,res.x)
chi1,coef1,model1=profile(q_hat,eps_hat,phase_hat)
# Profile q=1.6 separately, since it is the benchmark spacing ratio.
fixed=differential_evolution(lambda v: profile(1.6,float(v[0]),float(v[1]))[0],
    [(-args.epsilon_max,args.epsilon_max),(0,2*np.pi)],seed=1601,popsize=12,maxiter=180,tol=1e-7,polish=True)
eps16,phase16=map(float,fixed.x); chi16,coef16,model16=profile(1.6,eps16,phase16)
# Sensitivity profile with a deliberately relaxed |epsilon|<=0.5 range; not the benchmark range.
broad=differential_evolution(objective,[(-0.5,0.5),(args.q_min,args.q_max),(0,2*np.pi)],
    seed=2602,popsize=12,maxiter=250,tol=1e-7,polish=True,workers=1,updating='immediate')
eps_broad,q_broad,phase_broad=map(float,broad.x)
chi_broad,coef_broad,model_broad=profile(q_broad,eps_broad,phase_broad)
# Rough log-band resolution diagnostics.
unique_ell=np.unique(np.round(ells,8)); dln=np.diff(np.log(unique_ell)); median_dln=float(np.median(dln)); q_nyquist=float(np.exp(2*median_dln)); q_two_cycles=float(np.exp(np.log(unique_ell.max()/unique_ell.min())/2))
# Persist the descriptive fit and predictions.
base_k=2*len(pairs); nobs=n
bic0=chi0+base_k*np.log(nobs); bic1=chi1+(base_k+3)*np.log(nobs)
aic0=chi0+2*base_k; aic1=chi1+2*(base_k+3)
result={
 'fit_label':'exploratory effective-center GLS to public KiDS-1000 Blind C PeeE bandpowers; not official likelihood',
 'source_file':fits_path.name,'data_vector':'PeeE','n_bins':int(n),'n_tomographic_pairs':int(len(pairs)),
 'effective_ell_min':float(ells.min()),'effective_ell_max':float(ells.max()),'covariance_block':'COVMAT[80:200,80:200] under FITS extension ordering PneE then PeeE',
 'model':'(A_pair+B_pair*ln(ell/300)) * [1+epsilon*cos(2*pi*ln(ell/300)/ln(q)+phase)]',
 'smooth_null':{'chi2':chi0,'linear_parameters':base_k,'dof_nominal':nobs-base_k},
 'profile_fit':{'epsilon':eps_hat,'q':q_hat,'phase_rad':phase_hat,'chi2':chi1,'delta_chi2_vs_smooth':chi0-chi1,'linear_parameters':base_k,'dof_nominal':nobs-base_k-3,'optimizer_success':bool(res.success),'optimizer_message':str(res.message),'naive_delta_AIC_alt_minus_null':float(aic1-aic0),'naive_delta_BIC_alt_minus_null':float(bic1-bic0)},
 'q_1p6_profile':{'epsilon':eps16,'phase_rad':phase16,'chi2':chi16,'delta_chi2_vs_smooth':chi0-chi16},
 'relaxed_amplitude_sensitivity_abs_epsilon_le_0p5':{'epsilon':eps_broad,'q':q_broad,'phase_rad':phase_broad,'chi2':chi_broad,'delta_chi2_vs_smooth':chi0-chi_broad},
 'sampling_resolution':{'unique_band_centres':len(unique_ell),'median_delta_ln_ell':median_dln,'approx_log_sampling_nyquist_q':q_nyquist,'q_for_two_cycles_across_range':q_two_cycles},
 'limitations':['Blind C summary product; do not interpret as unblinded cosmological constraints.',
 'Uses effective band centres only; official bandpower windows/response are not applied.',
 'Does not include KiDS CAMB/HMcode, redshift-shift, intrinsic-alignment, calibration, or official scale-cut likelihood modules.',
 'The affine baseline per tomographic pair is descriptive and is not a ΛCDM prediction.',
 'Frequency scan incurs a look-elsewhere effect; delta-chi-square is not a calibrated detection significance.',
 'This fit tests only the log-periodic subtemplate; the lattice mass tower and Weyl coupling are not constrained by it.']}
(OUT/'kids_blind_bandpower_fit.json').write_text(json.dumps(result,indent=2))
with (OUT/'kids_blind_bandpower_fit.csv').open('w',newline='') as f:
    w=csv.writer(f); w.writerow(['bin1','bin2','band_index','ell_eff','value','sigma_diag','smooth_model','logperiodic_model','residual'])
    sig=np.sqrt(np.diag(C))
    for i,row in enumerate(data): w.writerow([int(row['BIN1']),int(row['BIN2']),int(row['ANGBIN']),ells[i],y[i],sig[i],model0[i],model1[i],y[i]-model1[i]])
# Plot one auto pair with diagonal errors, alongside its point-sampled fit.
mask=(data['BIN1']==1)&(data['BIN2']==1)
fig,ax=plt.subplots(figsize=(7.8,4.5))
ax.errorbar(ells[mask],y[mask],yerr=np.sqrt(np.diag(C))[mask],fmt='o',color='#12253F',capsize=2,label='KiDS Blind C bandpowers (auto bin 1)')
ax.plot(ells[mask],model0[mask],color='#667788',ls='--',label='smooth affine baseline')
ax.plot(ells[mask],model1[mask],color='#148A8A',lw=2,label='profiled log-periodic template')
ax.set_xscale('log'); ax.set_xlabel(r'effective multipole $\ell$'); ax.set_ylabel(r'band power $P_E^{EE}$ (released units)')
ax.set_title('Exploratory fit to blinded KiDS-1000 band powers',color='#12253F',fontweight='bold')
ax.legend(frameon=False,fontsize=8); ax.text(.01,-.22,'Effective-centre approximation only; not the official KiDS likelihood. Diagonal errors shown; fit used the 120×120 covariance block.',transform=ax.transAxes,fontsize=7.5,color='#667788')
fig.tight_layout(); fig.savefig(OUT/'kids_blind_fit_plot.png',dpi=220,bbox_inches='tight'); plt.close(fig)
print(json.dumps(result,indent=2))
