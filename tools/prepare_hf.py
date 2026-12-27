#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
# Copyright 2026 Fevzi Ege Yurtsevenler (AltaySec)
"""Build hf/: the dataset card (YAML header + README.md) and copies of the code and licence files,
so the Hugging Face repository works on its own."""
import os
import re
import shutil

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HF = os.path.join(ROOT, "hf")
GITHUB = "https://github.com/fevziegeyurtsevenler/altaybench-llm/blob/main/"
FILES = ["README.en.md", "LICENSE-DATA.md", "CITATION.cff", "CHANGELOG.md", "common.py", "scoring.py", "generate.py",
         "evaluate.py", "requirements.txt", "examples/baselines.py", "examples/toy_rows.jsonl",
         "tasks/altaybench_llm_inspect.py", "tasks/altaybench_llm.yaml", "tasks/lm_eval_utils.py", "tasks/to_preds.py",
         "tests/parity_test.py", "tests/keyword_rule_check.py"]


def public_links(text):
    """On Hugging Face only the card is open; the other files need approved access. Point to the open copies."""
    return re.sub(r"\]\((?!https?:|#)([^)]+)\)", lambda m: f"]({GITHUB}{m.group(1)})", text)


os.makedirs(HF, exist_ok=True)
with open(os.path.join(ROOT, "tools", "hf_header.yaml"), encoding="utf-8") as f:
    header = f.read()
with open(os.path.join(ROOT, "README.md"), encoding="utf-8") as f:
    body = f.read()
with open(os.path.join(HF, "README.md"), "w", encoding="utf-8") as f:
    f.write(header.rstrip() + "\n\n" + public_links(body))
print("hf/README.md")
for name in FILES:
    dst = os.path.join(HF, name)
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    with open(os.path.join(ROOT, name), encoding="utf-8") as f:
        text = f.read()
    if name.endswith(".md"):
        text = public_links(text)
    with open(dst, "w", encoding="utf-8") as f:
        f.write(text)
    print("hf/" + name)
shutil.copyfile(os.path.join(ROOT, "LICENSE"), os.path.join(HF, "LICENSE-CODE"))
print("hf/LICENSE-CODE")
