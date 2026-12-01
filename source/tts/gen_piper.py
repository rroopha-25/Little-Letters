import re, os, json, subprocess, glob
import numpy as np, soundfile as sf
from scipy.signal import resample_poly
from piper import PiperVoice
from piper.config import SynthesisConfig
T = open('/home/claude/build/template.html').read()
def items(name):
    out = []
    for l in re.search(r'const %s = `(.*?)`;' % name, T, re.S).group(1).strip().split('\n'):
        a = l.split('|'); out.append(dict(c=a[0], w=a[1] if len(a) > 1 else '', say=a[3] if len(a) > 3 else a[0]))
    return out
OUT = '/home/claude/build/site/audio'; SR = 24000
def load(d):
    m = glob.glob(f'/home/claude/cand/{d}/*.onnx')[0]; return PiperVoice.load(m, config_path=m + '.json')
def mk(v, ls=1.25):
    cfg = SynthesisConfig(length_scale=ls); ids = v.config.phoneme_id_map
    def say(t, ipa=False, scale=None):
        if ipa:
            miss = [ch for ch in t if ch not in ids]
            if miss: print('  MISSING SYMBOLS', t, miss)
            t = f'[[{t}]]'
        c = SynthesisConfig(length_scale=scale or ls)
        a = np.concatenate([x.audio_float_array for x in v.synthesize(t, syn_config=c)]).astype(np.float32)
        a = resample_poly(a, 160, 147) if v.config.sample_rate == 22050 else a
        idx = np.nonzero(np.abs(a) > 0.01)[0]
        if len(idx): a = a[max(0, idx[0] - 1200): idx[-1] + 2400]
        return a * (0.88 / (np.abs(a).max() or 1))
    return say
def gap(s): return np.zeros(int(SR * s), dtype=np.float32)
def mp3(x, rel):
    p = f'{OUT}/{rel}'; os.makedirs(os.path.dirname(p), exist_ok=True); sf.write(p + '.wav', x, SR)
    subprocess.run(['ffmpeg','-y','-loglevel','error','-i',p+'.wav','-af','highpass=f=90,equalizer=f=3000:t=q:w=1:g=3,acompressor=threshold=-20dB:ratio=3:attack=5:release=80,loudnorm=I=-16:TP=-1.5','-ar','24000','-ac','1','-codec:a','libmp3lame','-q:a','3',p],check=True); os.remove(p + '.wav')
hexname = lambda c: ''.join('%x' % ord(ch) for ch in c)
M = json.load(open(f'{OUT}/manifest.json'))
EN_NAME = dict(zip('ABCDEFGHIJKLMNOPQRSTUVWXYZ', ["ˈeɪ","bˈiː","sˈiː","dˈiː","ˈiː","ˈɛf","dʒˈiː","ˈeɪtʃ","ˈaɪ","dʒˈeɪ","kˈeɪ","ˈɛl","ˈɛm","ˈɛn","ˈoʊ","pˈiː","kjˈuː","ˈɑːɹ","ˈɛs","tˈiː","jˈuː","vˈiː","dˈʌbəl juː","ˈɛks","wˈaɪ","zˈiː"]))
EN_SND = dict(zip('ABCDEFGHIJKLMNOPQRSTUVWXYZ', ["ˈæ","bˈʌ","kˈʌ","dˈʌ","ˈɛ","fˈʌ","ɡˈʌ","hˈʌ","ˈɪ","dʒˈʌ","kˈʌ","lˈʌ","mˈʌ","nˈʌ","ˈɑː","pˈʌ","kwˈʌ","ɹˈʌ","sˈʌ","tˈʌ","ˈʌ","vˈʌ","wˈʌ","ks","jˈʌ","zˈʌ"]))

# ---------- English: voice C ----------
en = mk(load('vits-piper-en_US-hfc_female-medium'))
FOR = en('for')
for it in items('EN'):
    c = it['c']; h = hexname(c); nm = en(EN_NAME[c], True, 1.3); sn = en(EN_SND[c], True, 1.3); wd = en(it['w'])
    mp3(nm, f'en/{h}.mp3'); mp3(sn, f'en/{h}p.mp3')
    mp3(np.r_[nm, gap(.5), FOR, gap(.45), wd, gap(.6), wd], f'en/{h}w.mp3'); mp3(np.r_[sn, gap(.5), sn, gap(.5), wd, gap(.6), wd], f'en/{h}pw.mp3'); print('en', c, flush=True)
for it in items('EN_NUM'): mp3(en(it['say']), f'en/{hexname(it["c"])}.mp3')
for i, l in enumerate(["Hey, you got it!", "Great job!", "Well done!"]): mp3(en(l), f'en/praise{i}.mp3')
mp3(np.r_[en("Let's go to the next one,"), gap(.35), en("or try this one again!")], 'en/next.mp3'); mp3(en('Hooray!'), 'en/hooray.mp3')

# ---------- Spanish: voice B (Mexican) ----------
es = mk(load('vits-piper-es_MX-claude-high')); DE = es('de')
for it in items('ES'):
    c = it['c']; h = hexname(c); nm = es(it['say'], scale=1.3); wd = es(it['w'])
    mp3(nm, f'es/{h}.mp3'); mp3(np.r_[nm, gap(.45), DE, gap(.4), wd, gap(.6), wd], f'es/{h}w.mp3'); print('es', c, flush=True)
for i, l in enumerate(["¡Lo lograste!", "¡Muy bien!", "¡Buen trabajo!"]): mp3(es(l), f'es/praise{i}.mp3')
mp3(np.r_[es("¡Vamos a la siguiente,"), gap(.35), es("o intenta esta otra vez!")], 'es/next.mp3')

# ---------- Hindi: voice B ----------
hi = mk(load('vits-piper-hi_IN-pratham-medium')); SE = hi('से')
HI_PH = {'ङ':'ŋˈə', 'ञ':'ɲˈə', 'ण':'ɳˈə', 'ष':'ʂˈə', 'ज्ञ':'ɡjˈə', 'ऋ':'ɾˈɪ'}
for name in ('HI_SWAR', 'HI_VY'):
    for it in items(name):
        c = it['c']; h = hexname(c); ls = hi(HI_PH[c], True, 1.3) if c in HI_PH else hi(c, scale=1.3); wd = hi(it['w'])
        mp3(ls, f'hi/{h}.mp3'); mp3(np.r_[ls, gap(.5), SE, gap(.4), wd], f'hi/{h}w.mp3'); print('hi', c, flush=True)
for i, l in enumerate(["शाबाश!", "बहुत बढ़िया!", "वाह!"]): mp3(hi(l), f'hi/praise{i}.mp3')
mp3(np.r_[hi("चलो अगले पर चलें,"), gap(.35), hi("या इसे फिर से करें!")], 'hi/next.mp3')
print('DONE piper')
