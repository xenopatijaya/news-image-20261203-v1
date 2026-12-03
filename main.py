# SPDX-License-Identifier: MIT
"""News-image entry: copies the entry.png beside this file to /output/entry.png.
Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for /output."""
import os, shutil

src = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
dst_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(dst_dir, exist_ok=True)
shutil.copyfile(src, os.path.join(dst_dir, "entry.png"))
