"""Original 30 second stereo cue. 96 bpm, 24 fps, 15 frames per beat."""
import numpy as np
from scipy import signal
from scipy.io.wavfile import write
R=44100
N=30*R
rng=np.random.default_rng(102)
y=np.zeros((N,2))
def at(f,w,p=.5):
 j=round((f-1)*R/24)
 if j<N:y[j:j+len(w)]+=w[:N-j,None]*np.sqrt([1-p,p])
def time(sec):return np.arange(round(sec*R))/R
def noise(t,low,high):
 v=signal.sosfilt(signal.butter(2,[low,high],fs=R,btype='bandpass',output='sos'),rng.normal(size=len(t)))
 return v/np.std(v)
t=time(30)
# Wide eaves, soft urban rumble and drops on glass
for i in range(2):
 y[:,i]=(.012*noise(t,300,9200)+.011*noise(t,90,470))*(1+.14*np.sin(.86*t+i))
u=time(.086)
for k in range(3700):
 rate=rng.uniform(520,4700)
 at(rng.uniform(1,719),rng.uniform(.004,.036)*np.sin(2*np.pi*rate*u*(1+3.7*u))*np.exp(-u*rng.uniform(65,380)),rng.random())
# Felt keys, warm string swell, delayed bell melody
def note(f,n,vol,p,voice='felt'):
 freq=440*2**((n-69)/12)
 t=time(4.2);phase=2*np.pi*freq*t
 if voice=='bow':
  w=(np.sin(phase-.23*np.cos(t*27))+np.sin(phase*1.004)*.72+.16*np.sin(phase*2))*np.sin(np.pi*t/4.2)**1.7
 else:
  tones=[(1,1),(2.004,.32),(3.011,.19),(4.028,.07)] if voice=='felt' else [(1,1),(2.001,.32),(3.99,.18),(5.42,.08)]
  w=sum(g*np.sin(phase*k)*np.exp(-t*(.75+.36*k)) for k,g in tones)*(1-np.exp(-185*t))
  w+=.013*noise(t,180,2600)*np.exp(-60*t)
 for tick,g in [(0,1),(4.8,.16),(9.6,.08),(14.4,.04)]:at(f+tick,vol*g*w,p if not tick else 1-p)
for i,ch in enumerate([[38,45,53,60,64],[34,41,53,57,60],[41,48,55,57,64],[36,43,52,55,62],[38,45,53,60,64],[34,41,53,57,64],[31,43,50,58,62],[33,40,52,58,61],[38,45,53,60,64],[34,41,53,57,64],[33,40,53,58,64]]):
 f=1+i*60
 for k,n in enumerate(ch):
  note(f+[0,7.5,15,22.5,30][k],n,.087-.008*k,.23+.125*k)
  if i>=2 and k>1:note(f,n,.013+.001*i,.8 if k==4 else .22,'bow')
 note(f+45,ch[2]+12,.037,.64)
for f,n in [(31,76),(46,77),(68.5,81),(113.5,76),(136,72),(151,76),(181,74),(211,69),(241,76),(256,77),(278.5,84),(308.5,81),(331,79),(361,77),(376,74),(406,72),(421,73),(466,69),(481,76),(496,77),(518.5,81),(556,88),(594,84),(609,81)]:
 note(f,n,.076,.57,'glass')
# Petal, hand, clasp, sparks
for f,d,v in [(122,.48,.018),(236,.64,.028),(377,.42,.02),(446,.45,.023),(645,.9,.052)]:
 u=time(d);at(f,noise(u,270,3100)*v*np.sin(np.pi*u/d)**2,.36)
for f in (537,565,582):
 u=time(.77);at(f,(.1*np.sin(2*np.pi*2317*u)+.065*np.sin(2*np.pi*3266*u))*np.exp(-u*8)+.14*noise(u,900,9000)*np.exp(-160*u),.39)
for j in range(100):
 u=time(.08);at(rng.uniform(566,665),rng.uniform(.018,.078)*noise(u,1800,12000)*np.exp(-u*98),rng.uniform(.17,.82))
for f in [515,551,581,607,629,647]:
 u=time(.55);at(f,.15*np.sin(2*np.pi*(56*u+2*(1-np.exp(-u*22))))*np.exp(-u*9))
y*=np.interp(t,[0,.5,24,26,27.4,30],[0,1,1,.56,.03,0])[:,None]
u=time(2.38);at(604,.074*noise(u,250,4800)*(u/2.38)**2)
u=time(2)
for p in [0,1]:
 at(670,.12*noise(u,1000,11500)*np.exp(-16*u)+.21*noise(u,65,800)*np.exp(-2.6*u),p)
at(670,.48*np.sin(2*np.pi*(37*u+6*(1-np.exp(-20*u))))*np.exp(-2.6*u))
at(680,.062*np.sin(2*np.pi*1661*u)*np.exp(-2*u))
y=np.tanh(y*2.1)*np.clip((30-t[:,None])/.4,0,1)
write('audio/after_rain.wav',R,(y*28800/np.max(np.abs(y))).astype('int16'))
