"""Rebuild index.html from build/base.html by running every patch in build/order.txt.

    python3 build/build.py

Run it from the repo root after adding or changing a patch, then commit index.html too.
"""
import os, shutil, subprocess, sys

root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
build = os.path.join(root, 'build')
out = os.path.join(root, 'index.html')
tmp = out + '.tmp'
shutil.copyfile(os.path.join(build, 'base.html'), tmp)
order = [l.strip() for l in open(os.path.join(build, 'order.txt')) if l.strip() and not l.startswith('#')]
for name in order:
    r = subprocess.run([sys.executable, os.path.join(build, 'patches', name), tmp], capture_output=True, text=True)
    if r.returncode:
        os.remove(tmp)
        sys.exit(f'Patch {name} failed:\n{r.stderr or r.stdout}')
    print('applied', name)
os.replace(tmp, out)
print('index.html rebuilt from', len(order), 'patches')
