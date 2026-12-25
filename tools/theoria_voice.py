#!/usr/bin/env python3
"""E-171: one steady voice for each of THEORIA's cast. tools/theoria.py runs this; it is not run by hand.

    PYTHON tools/theoria_voice.py conds|tokens|wavs JOB.json

The house's voice designs a voice afresh for every line, so one speaker's lines sound like several people. Here the voice is
designed once, as a sample, and every line is spoken from that sample by Chatterbox Turbo. Its two models are loaded one at a
time, each in a process of its own that ends, so the machine never holds both. PYTHON is a virtual environment with
chatterbox-tts in it; the models are read from the Hugging Face cache and nothing is downloaded.

JOB.json: {"work": folder, "voices": {name: sample.wav}, "lines": [{"voice", "text", "seed", "out": file.wav}]}
"""
import json, os, sys, time
from pathlib import Path

os.environ.setdefault("HF_HUB_OFFLINE", "1")
import torch
from huggingface_hub import snapshot_download
from safetensors import safe_open
from safetensors.torch import load_file
from chatterbox import tts_turbo as tt

job = json.load(open(sys.argv[2]))
work, dev = Path(job["work"]), "cpu"                        # on the graphics chip the caches run to 6 GB
torch.set_num_threads(6)
here = Path(snapshot_download(tt.REPO_ID, local_files_only=True, allow_patterns=["*.safetensors", "*.json", "*.txt", "*.pt"]))


def key(line):
    return work / ("%s-%d.tok.pt" % (Path(line["out"]).stem, line["seed"]))


def fill(module, name):
    """A model's weights, one tensor at a time, so they are never held twice."""
    module.eval()
    own = module.state_dict()
    with safe_open(str(here / name), "pt") as f:
        if set(f.keys()) != set(own):
            raise SystemExit("%s is not what this model expects" % name)
        for k in f.keys():
            own[k].copy_(f.get_tensor(k))
    return module


def renderer():
    return fill(tt.S3Gen(meanflow=True), "s3gen_meanflow.safetensors")


def conds():
    """What each voice's sample is, to both models."""
    me = tt.ChatterboxTurboTTS.__new__(tt.ChatterboxTurboTTS)
    me.device, me.ve, me.s3gen = dev, fill(tt.VoiceEncoder(), "ve.safetensors"), renderer()
    me.t3 = type("T3", (), {"hp": type("Hp", (), {"speech_cond_prompt_len": 375})})
    for name, wav in job["voices"].items():
        me.prepare_conditionals(wav, exaggeration=0.0)
        me.conds.to("cpu").save(work / (name + ".cond.pt"))


def tokens():
    """Each line as speech tokens, by the larger model."""
    hp = tt.T3Config(text_tokens_dict_size=50276)
    hp.llama_config_name, hp.speech_tokens_dict_size, hp.input_pos_emb = "GPT2_medium", 6563, None
    hp.speech_cond_prompt_len, hp.use_perceiver_resampler, hp.emotion_adv = 375, False, False
    torch.set_default_dtype(torch.float16)
    t3 = tt.T3(hp)
    torch.set_default_dtype(torch.float32)
    t3.load_state_dict(load_file(here / "t3_turbo_v1.safetensors"), assign=True)   # the file itself, mapped, and no copy of it
    t3.eval()
    del t3.tfmr.wte
    tok = tt.AutoTokenizer.from_pretrained(here)
    for line in job["lines"]:
        c = tt.Conditionals.load(work / (line["voice"] + ".cond.pt")).t3.to(device=dev)
        torch.manual_seed(line["seed"])
        ids = tok(tt.punc_norm(line["text"]), return_tensors="pt").input_ids.to(dev)
        got = t3.inference_turbo(t3_cond=c, text_tokens=ids, temperature=0.7, max_gen_len=500)
        torch.save(got[got < 6561].cpu(), key(line))


def wavs():
    import soundfile as sf
    s3, rest, mark = renderer(), torch.tensor([tt.S3GEN_SIL] * 3), tt.perth.PerthImplicitWatermarker()
    ref = {v: tt.Conditionals.load(work / (v + ".cond.pt")).to(dev).gen for v in job["voices"]}
    for line in job["lines"]:
        torch.manual_seed(line["seed"])
        y, _ = s3.inference(speech_tokens=torch.cat([torch.load(key(line)), rest]).to(dev), ref_dict=ref[line["voice"]], n_cfm_timesteps=2)
        sf.write(line["out"], mark.apply_watermark(y.squeeze(0).float().cpu().numpy(), sample_rate=tt.S3GEN_SR), tt.S3GEN_SR)


t = time.time()
with torch.inference_mode():
    {"conds": conds, "tokens": tokens, "wavs": wavs}[sys.argv[1]]()
print("%s: %.0f s" % (sys.argv[1], time.time() - t), flush=True)
