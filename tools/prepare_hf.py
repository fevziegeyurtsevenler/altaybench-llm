#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
# Copyright 2026 Fevzi Ege Yurtsevenler (AltaySec)
"""Build hf/: the dataset card (YAML header + README.md) and copies of the code and licence files,
so the Hugging Face repository works on its own."""
import os
import shutil

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HF = os.path.join(ROOT, "hf")
FILES = ["README.en.md", "LICENSE-DATA.md", "CITATION.cff", "CHANGELOG.md", "common.py", "generate.py",
         "evaluate.py", "requirements.txt", "examples/baselines.py"]

with open(os.path.join(ROOT, "tools", "hf_header.yaml"), encoding="utf-8") as f:
    header = f.read()
with open(os.path.join(ROOT, "README.md"), encoding="utf-8") as f:
    body = f.read()
with open(os.path.join(HF, "README.md"), "w", encoding="utf-8") as f:
    f.write(header.rstrip() + "\n\n" + body)
print("hf/README.md")
for name in FILES:
    dst = os.path.join(HF, name)
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    shutil.copyfile(os.path.join(ROOT, name), dst)
    print("hf/" + name)
shutil.copyfile(os.path.join(ROOT, "LICENSE"), os.path.join(HF, "LICENSE-CODE"))
print("hf/LICENSE-CODE")
