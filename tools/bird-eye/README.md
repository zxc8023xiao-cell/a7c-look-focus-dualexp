# BirdEye source/build provenance

`bird_eye_mod.c` is the source of `mods/BirdEye.mod` (SMOD v2).
`build_birdmod.py` builds it with the existing A7C local research SDK:

- `A7C_LOOK_ROOT` defaults to `C:\tools\a7c-look` (MLV2 `pack_smod.py`, `mod_rt.h`, `build-zvc/mod_v2_bss.ld`).
- ARM toolchain defaults to `C:\tools\a7c-dev\arm-toolchain\bin`.
- Output: `tools/bird-eye/build/BirdEye.mod`.

The mod source is original code by `zxc8023xiao-cell`, except that it includes the local
`mod_rt.h` helper by the a7c-look/MLV2 project. Weight binaries and upstream research are
credited in `docs/bird-eye.md` and `models/README.md`; those weights are non-commercial.

`BirdEye.mod` is SMOD v2 with `--auto-on` and a native submenu item
(`识别模型`, options `v4优先级|C1基础|原厂动物`, default 0 = v4优先级, since v0.15.0).
Option 0/1 map to `B:/BirdEye/v4.bin` / `B:/BirdEye/c1.bin`; option 2 (`BIRD_SELMAX`) is the
stock factory model (no SD file, just un-binds the RAM override). Earlier 6-option releases
(v0.13.0–v0.14.1) also had experimental v1/v2/v3/v5 entries; they were withdrawn in
v0.15.0. It has no SMOD hooks, so it can coexist with FocusBracket, DblExp etc.
