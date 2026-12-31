#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build the BirdEyeA7C SMOD v2 model selector (no flash, SD boot loader)."""
from __future__ import annotations
import pathlib, re, subprocess, sys, json, os

ROOT = pathlib.Path(r'C:\tools\a7c-look')
SRC = pathlib.Path(r'C:\Users\cocoro\Documents\deepseek-harness\default-workspace\a7c-bird-eye-distill\sd_mod')
OUT = SRC / 'build'
MLV2 = ROOT / 'mlv2'
MODSRC = ROOT / 'mod-src'
TC = pathlib.Path(r'C:\tools\a7c-dev\arm-toolchain\bin')
GCC = TC / 'arm-none-linux-gnueabihf-gcc.exe'
LD = TC / 'arm-none-linux-gnueabihf-ld.exe'
READELF = TC / 'arm-none-linux-gnueabihf-readelf.exe'
FLAGS = [
    '-mthumb', '-mcpu=cortex-a5', '-mfpu=vfpv3-d16', '-mfloat-abi=hard',
    '-Os', '-ffreestanding', '-fno-builtin', '-nostdlib', '-nostartfiles',
    '-fno-stack-protector', '-fomit-frame-pointer', '-fno-tree-loop-distribute-patterns',
    '-ffunction-sections', '-fdata-sections', '-Wall', '-Wextra', '-Wno-unused-parameter',
    '-fpie', '-fvisibility=hidden', '-I', str(MODSRC), '-I', str(MLV2),
]

def run(cmd, **kw):
    r = subprocess.run([str(c) for c in cmd], capture_output=True, text=True, encoding='utf-8', errors='replace', **kw)
    return r.returncode, (r.stdout or '') + (r.stderr or '')

def main():
    OUT.mkdir(parents=True, exist_ok=True)
    tmp = OUT / 'tmp'; tmp.mkdir(exist_ok=True)
    os.environ['TMP'] = str(tmp); os.environ['TEMP'] = str(tmp)
    rc, libgcc = run([GCC, '-mthumb', '-mfloat-abi=hard', '-print-libgcc-file-name'])
    libgcc = libgcc.strip().splitlines()[-1]
    obj = OUT / 'bird_eye_mod.o'; elf = OUT / 'bird_eye_mod.elf'; mod = OUT / 'BirdEye.mod'
    rc, out = run([GCC, *FLAGS, '-c', SRC / 'bird_eye_mod.c', '-o', obj])
    print(out)
    if rc != 0: print('CC FAIL', rc); return 1
    rc, out = run([LD, '--build-id=none', '--gc-sections', '-u', 'bird_life', '-u', 'bird_cfg',
                   '-T', ROOT / 'build-zvc' / 'mod_v2_bss.ld', obj, libgcc, '-o', elf])
    print(out)
    if rc != 0: print('LD FAIL', rc); return 1
    rc, sec = run([READELF, '-SW', elf])
    m = re.search(r'\.bss\s+NOBITS\s+[0-9a-f]+\s+[0-9a-f]+\s+([0-9a-f]+)', sec)
    bss = int(m.group(1), 16) if m else 0
    print('bss', bss)
    if bss != 8:
        print('WARNING bss != 8:', bss)
    rc, out = run([sys.executable, 'pack_smod.py', '--elf', elf, '--name', '鸟眼模型',
                   '--on', 'bird_life', '--off', 'bird_life', '--bss', str(bss), '--auto-on',
                   '--submenu-bss-off', '0', '--submenu-cfg', 'bird_cfg',
                   '--submenu-item', '识别模型:1:v5分级兜底|v4优先级|v3公开蒸馏|v2公开蒸馏|C1旧版|原厂动物',
                   '--out', mod], cwd=MLV2)
    print(out)
    if rc != 0: print('PACK FAIL', rc); return 1
    print('MOD', mod, mod.stat().st_size)
    return 0

if __name__ == '__main__':
    raise SystemExit(main())
