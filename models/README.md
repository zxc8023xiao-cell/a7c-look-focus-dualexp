# BirdEye models (A7C FW 2.00, SA-AED `0x0E`)

These two 1,075,588-byte files are **modified bird-eye weight candidates** for `BirdEye.mod` (v0.15.0).
They are A7C-layout derivatives of the C1 weights from
[3D6P-awa/a7r3a-bird-eye](https://github.com/3D6P-awa/a7r3a-bird-eye). That project and its
weights are © 2026 3D6P-awa (A7R3A Research Contributors), under the
**A7R3A Research Non-Commercial License v1.0** (included here as
`LICENSE-A7R3A-RESEARCH-NONCOMMERCIAL-v1.0.txt`). The files here are **modified**:
C1 was ported from the A7R3A `0x0C` layout to A7C `0x0E`; v4 was fine-tuned from public
bird-eye labels on top of C1/v3. No endorsement by the original authors is implied.

| file | menu label | notes | SHA-256 |
|---|---|---|---:|
| `v4.bin` | v4优先级 (default) | Priority-weighted continuation of v3: eye is the only positive, head/body/background eye-free windows are layered hard negatives. Best low-background profile; real-camera tested (user feedback: v3 improved; v4 default; v5 graded fallback caused visibly more background triggers and was withdrawn). | `ab06ce0d6036ce36c437efae686004a0fd5a7e585f1914c03befaedbd8f69182` |
| `c1.bin` | C1基础 | Earliest A7C base: A7R3A C1 ported from `0x0C` to A7C `0x0E`; original starting point. | `f4f3729277c629828bb96592587fb50a31af59ef7bdc760c9e16591f4d1b6a21` |

In v0.15.0 the menu was simplified to `v4优先级 | C1基础 | 原厂动物`. The experimental
v1/v2/v3/v5 weights were removed from the current tree; they remain in git history/tags
`v0.14.1` and earlier (see `docs/bird-eye.md` for what was tried).

The unmodified stock A7C `sa_aed.bin` is **not** redistributed. Selecting 原厂动物 in the mod
simply removes the RAM bind, exposing the camera ROM file again.

Training data attribution: BirdGaze_v2 (Tomas Fitas Santos; Zenodo DOI
`10.5281/zenodo.20241043`, academic/non-commercial) and CUB-200-2011 (Wah et al., Caltech,
DOI `10.22002/D1.20098`, non-commercial research/education). Neither dataset is redistributed
here. See [`docs/bird-eye.md`](../docs/bird-eye.md) for provenance, metrics and limits.

These weight files are for non-commercial research only and inherit the upstream licence
conditions (attribution, licence text, mark modified, no commercial use or paid redistribution).
Sony firmware/rights remain with Sony.
