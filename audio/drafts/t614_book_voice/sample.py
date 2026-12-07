import sys, os, re
sys.path.insert(0, os.getcwd()+"/tools")
import bookaudio as b, numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
out=sys.argv[1]; os.makedirs(out,exist_ok=True)
d=open("docs/quotations-book-draft.md").read()
note=d.split("## A NOTE BEFORE THE PAGES")[1].split("\n---")[0].strip().split("\n\n")
flow=[p for p in d.split("### FLOW")[1].split("\n###")[0].strip().split("\n\n")]
q=open("docs/quotations.md").read().split("**001 ROVERCUB**")[1]
quote=" ".join(re.findall(r"^> ?(.*)$", q.split("\n**0")[0], re.M))
paras=["The Colours Within the Words."]+note[1:4]+["Rovercub.", quote]
say=[b.speakable(b.plain(p.replace("\n"," "))) for p in paras]
print("\n".join(say)); assert not re.search(r"\bdaemon|\bdemon"," ".join(say),re.I)
k=Kokoro(b.KOKORO+"/kokoro-v1.0.onnx", b.KOKORO+"/voices-v1.0.bin")
V={"A-colour":({"af_heart":.5,"bf_emma":.5},.9,.4),"B-keeper":({"bm_fable":.6,"am_michael":.4},.92,.4),
   "C-eighteen":({"af_bella":.34,"bm_george":.33,"af_sky":.33},.93,.35)}
for n,(bl,sp,se) in V.items():
    st=sum(k.get_voice_style(x)*(w/sum(bl.values())) for x,w in bl.items()).astype(np.float32)
    ps=[]
    for p in say:
        for c in b.chunks(p):
            ps+= [k.create(c,voice=st,speed=sp,lang="en-us",sentence_pause=se,clause_pause=.1)[0], b.silence(.3)]
        ps.append(b.silence(.6))
    y=np.concatenate(ps); y=y/np.abs(y).max()*.89
    sf.write(f"{out}/{n}.wav",y,b.SR)
    os.system(f"ffmpeg -y -loglevel error -i {out}/{n}.wav -c:a libmp3lame -b:a 96k {out}/{n}.mp3"); print(n,len(y)/b.SR)
