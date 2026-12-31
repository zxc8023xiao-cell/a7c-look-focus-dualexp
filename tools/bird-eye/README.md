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
(`识别模型`, options `v5分级兜底|v4优先级|v3公开蒸馏|v2公开蒸馏|C1旧版|原厂动物`, default 1 = v4优先级 since v0.14.1; v0.14.0 briefly defaulted to option 0 = v5分级兜底 after real-camera feedback of more background triggers).
Options 0..4 map to `B:/BirdEye/{v5,v4,v3,v2,c1}.bin`; option 5 is the stock factory model
(no SD file, just un-binds the RAM override). `v1实验` was removed from the 6-option menu
(the file stays in models/ for history). It has no SMOD hooks, so it can coexist with
FocusBracket, DblExp etc.
