#!/usr/bin/env python3
import os, hashlib, sys, json
root = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
paths = {
    "wav2lip": os.path.join(root, "worker","weights","wav2lip","Wav2Lip.pth"),
    "xtts_dir": os.path.join(root, "worker","weights","xtts")
}
report = {"wav2lip": None, "xtts_files": []}
if os.path.exists(paths["wav2lip"]):
    h = hashlib.sha256(open(paths["wav2lip"],'rb').read()).hexdigest()
    report["wav2lip"] = {"path": paths["wav2lip"], "sha256": h}
if os.path.isdir(paths["xtts_dir"]):
    for n in os.listdir(paths["xtts_dir"]):
        p = os.path.join(paths["xtts_dir"], n)
        if os.path.isfile(p):
            report["xtts_files"].append({"file": p, "sha256": hashlib.sha256(open(p,'rb').read()).hexdigest()})
print(json.dumps(report, indent=2))
if report["wav2lip"] is None:
    print("[warn] Wav2Lip weights not found.")

