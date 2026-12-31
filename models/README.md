# BirdEye models (A7C FW 2.00, SA-AED `0x0E`)

These six 1,075,588-byte files are **modified bird-eye weight candidates** for `BirdEye.mod`.
(`v1.bin` is a retained historical/experimental file and is no longer listed in the v0.14.x menu.)
They are A7C-layout derivatives of the C1 weights from
[3D6P-awa/a7r3a-bird-eye](https://github.com/3D6P-awa/a7r3a-bird-eye). That project and its
weights are © 2026 3D6P-awa (A7R3A Research Contributors), under the
**A7R3A Research Non-Commercial License v1.0** (included here as
`LICENSE-A7R3A-RESEARCH-NONCOMMERCIAL-v1.0.txt`). The files here are **modified**:
C1 was ported from the A7R3A `0x0C` layout to A7C `0x0E`; v1/v2/v3/v4/v5 were further
fine-tuned on public bird-eye labels. No endorsement by the original authors is implied.

| file | menu label | notes | SHA-256 |
|---|---|---|---:|
| `v5.bin` | v5分级兜底 (optional since v0.14.1) | Graded priority fallback: score target eye 1.0 > head 0.62 > body 0.55 > background 0.0. When no eye is confident the camera can accept a head/body window as a lower-priority fallback. Better eye recall/localization than v4 on public held-out; pure-background window ≥Tlow rises (eBird val 13.1→20.4%). Not yet camera-tested | `f3f4ac79c5789d373092182ec62ca2f238f224c154a52f16b4add667d62dca30` |
| `v4.bin` | v4优先级 (default again since v0.14.1) | Priority-weighted (eye positive; head/body/background hard negatives) continuation of v3; lower non-eye false positives, more conservative eye scores | `ab06ce0d6036ce36c437efae686004a0fd5a7e585f1914c03befaedbd8f69182` |
| `v3.bin` | v3公开蒸馏 | Public-data distill v3 ep02 (previous default); slightly better eye-score recall, higher non-eye false positives | `3705d498ba5bb35f71545df45b790c4036ef67dac1486f780d1a09694d48d789` |
| `v2.bin` | v2公开蒸馏 | Public-data distill v2 ep04 | `66f929739b97d6c7098da4be594d23ae59aa8949364cdf1565e493acbeb9ded8` |
| `c1.bin` | C1旧版 | Legacy C1 port | `f4f3729277c629828bb96592587fb50a31af59ef7bdc760c9e16591f4d1b6a21` |
| `v1.bin` | (not in v0.14.0 menu) | Historical experimental; negative overconfidence — not recommended | `17296290f48ec68170be9c09410afc6e4d4e864b50f715caa45cff8a7d51f1ac` |

The unmodified stock A7C `sa_aed.bin` is **not** redistributed. Selecting 原厂动物 in the mod
simply removes the RAM bind, exposing the camera ROM file again.

Training data attribution: BirdGaze_v2 (Tomas Fitas Santos; Zenodo DOI
`10.5281/zenodo.20241043`, academic/non-commercial) and CUB-200-2011 (Wah et al., Caltech,
DOI `10.22002/D1.20098`, non-commercial research/education). Neither dataset is redistributed
here. See [`docs/bird-eye.md`](../docs/bird-eye.md) for full provenance, metrics and limits.

These weight files are for non-commercial research only and inherit the upstream licence
conditions (attribution, licence text, mark modified, no commercial use or paid redistribution).
Sony firmware/rights remain with Sony.
