import sys, json, subprocess, re, numpy as np, soundfile as sf
from scipy import signal
def ebu(path):
    out = subprocess.run(['ffmpeg','-nostats','-i',path,'-af','ebur128=peak=true:framelog=quiet','-f','null','-'],capture_output=True,text=True).stderr
    s = out[out.rfind('Summary'):]
    I=float(re.search(r'I:\s+(-?[\d.]+) LUFS',s).group(1)); LRA=float(re.search(r'LRA:\s+([\d.]+) LU',s).group(1))
    TP=float(re.search(r'Peak:\s+(-?[\d.inf]+) dBFS',s).group(1))
    # short-term max
    out2 = subprocess.run(['ffmpeg','-nostats','-loglevel','verbose','-i',path,'-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr
    S=[float(x) for x in re.findall(r'S:\s+(-?[\d.]+)',out2)]
    M=[float(x) for x in re.findall(r'M:\s+(-?[\d.]+)',out2)]
    return dict(I=I,LRA=LRA,TP=TP,Smax=max(S),Mmax=max(M))
def analyze(path):
    x, sr = sf.read(path, always_2d=True); x=x.astype(np.float64)
    L,R=x[:,0],x[:,1]; mono=(L+R)/2; side=(L-R)/2
    r=ebu(path)
    peak=np.max(np.abs(x)); r['sample_peak_dBFS']=20*np.log10(peak)
    r['clip_samples_>=-0.1dBFS']=int(np.sum(np.abs(x)>=10**(-0.1/20)))
    r['clip_runs_3plus']=int(sum(1 for ch in (L,R) for _ in [0] if False))
    # consecutive identical full-scale-ish samples
    runs=0
    for ch in (L,R):
        a=np.abs(ch)>=0.98*peak
        d=np.diff(np.concatenate([[0],a.astype(int),[0]])); st=np.where(d==1)[0]; en=np.where(d==-1)[0]
        runs+=int(np.sum((en-st)>=3))
    r['flat_top_runs_ge3']=runs
    rms=np.sqrt(np.mean(mono**2)); r['crest_dB']=20*np.log10(peak/rms); r['PLR_dB']=r['TP']-r['I']
    r['dc_offset']=float(np.mean(mono))
    # stereo
    r['LR_corr']=float(np.corrcoef(L,R)[0,1])
    r['side_to_mid_dB']=10*np.log10(np.mean(side**2)/np.mean(mono**2))
    r['LR_balance_dB']=10*np.log10(np.mean(L**2)/np.mean(R**2))
    # low-freq mono compatibility
    b,a=signal.butter(4,150/(sr/2)); lL=signal.filtfilt(b,a,L); lR=signal.filtfilt(b,a,R)
    r['corr_below150Hz']=float(np.corrcoef(lL,lR)[0,1])
    # spectrum (Welch) band energies relative to total
    f,P=signal.welch(mono,sr,nperseg=8192)
    bands=[(20,60),(60,150),(150,400),(400,1000),(1000,2500),(2500,5000),(5000,10000),(10000,16000),(16000,24000)]
    tot=np.sum(P[(f>=20)&(f<24000)])
    r['bands_dB_rel']={f'{lo}-{hi}':round(10*np.log10(np.sum(P[(f>=lo)&(f<hi)])/tot),1) for lo,hi in bands}
    # harshness: 2-5k vs 200-2k
    r['harsh_2k5k_vs_200_2k_dB']=10*np.log10(np.sum(P[(f>=2000)&(f<5000)])/np.sum(P[(f>=200)&(f<2000)]))
    r['spectral_centroid_Hz']=float(np.sum(f*P)/np.sum(P))
    # rolloff (highest freq with energy within 60 dB of max), indicates codec lowpass
    Pd=10*np.log10(P+1e-30); mx=Pd.max(); r['hf_rolloff_-60dB_Hz']=float(f[np.where(Pd>mx-60)[0].max()])
    # noise floor: quietest 5% of 50 ms windows (ignoring digital silence), plus head/tail
    w=int(0.05*sr); n=len(mono)//w; wr=np.sqrt(np.mean(mono[:n*w].reshape(n,w)**2,axis=1))
    nz=wr[wr>1e-7]; r['noise_floor_p5_dBFS']=20*np.log10(np.percentile(nz,5)) if len(nz) else None
    r['first_0.3s_dBFS']=20*np.log10(np.sqrt(np.mean(mono[:int(.3*sr)]**2))+1e-12)
    r['last_0.5s_dBFS']=20*np.log10(np.sqrt(np.mean(mono[-int(.5*sr):]**2))+1e-12)
    # leading/trailing silence
    thr=10**(-60/20); idx=np.where(np.abs(mono)>thr)[0]; r['lead_silence_s']=idx[0]/sr; r['trail_silence_s']=(len(mono)-idx[-1])/sr
    r['duration_s']=len(mono)/sr; r['sr']=sr
    return r
res={p:analyze(p) for p in sys.argv[1:]}
print(json.dumps(res,indent=1,default=float))
