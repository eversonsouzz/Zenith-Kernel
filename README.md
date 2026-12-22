# Zenith Kernel — Linux 6.18 for Samsung Galaxy A73 5G (`a73xq` / SM-A736B)

[![Build](https://github.com/eversonsouzz/Zenith-Kernel/actions/workflows/build.yml/badge.svg)](https://github.com/eversonsouzz/Zenith-Kernel/actions/workflows/build.yml)
[![Linux](https://img.shields.io/badge/Linux-6.18.39%20GKI-informational.svg)](Makefile)
[![ACK](https://img.shields.io/badge/ACK-android17--6.18%20(KMI%206)-success.svg)](gki/aarch64/abi.stg)
[![SoC](https://img.shields.io/badge/SoC-SM7325%20%2F%20QCM6490-orange.svg)](arch/arm64/boot/dts/vendor)
[![Device](https://img.shields.io/badge/Device-Galaxy%20A73%205G%20(a73xq)-blueviolet.svg)](arch/arm64/boot/dts/samsung/a73xq)
[![License: GPL-2.0-only](https://img.shields.io/badge/License-GPL--2.0--only-blue.svg)](COPYING)

[Branches](#branches) · [Guides](#guides--documentation) · [Hardware Support](#hardware-support) · [Kernel Configuration](#kernel-configuration) · [Repository Layout](#repository-layout) · [Building](#building) · [CI & Artifacts](#ci--artifacts) · [Credits](#credits)

Clean, standalone **Linux 6.18.39 (Google ACK `android17-6.18-2026-12_r4` GKI, KMI 6)** kernel source tree for the **Samsung Galaxy A73 5G (`SM-A736B` / `a73xq`, Snapdragon 778G / `SM7325`)** — the next-generation evolution of Aurora Kernel, porting Qualcomm's QCM6490/SM7325 (`yupik`) SoC stack and all 283 Galaxy A73 5G hardware & One UI modules to **Android 17 / Linux 6.18**.

> [!NOTE]
> **Strict Android 17 (`android17-6.18` KMI 6) GKI Compatibility**
>
> Zenith Kernel keeps every packaged vendor module (`vendor_boot.img`, 283 `.ko` modules) **100% compliant with Google's official `android17-6.18` KMI symbol surface** ([`gki/aarch64/abi.stg`](gki/aarch64/abi.stg), `10,030/10,030` CRCs matched, `module_layout=0xee9c6aa0`).
>
> Key highlights built into Zenith Kernel:
> - **100% Strict KMI Audited:** every CI build runs [`scripts/aurora/check-kmi.py`](scripts/aurora/check-kmi.py) on `out/gki/Module.symvers` and [`scripts/aurora/check-kmi-modules.py`](scripts/aurora/check-kmi-modules.py) across all **283 packaged `.ko` modules** in exact `modules.load` boot order (`0` non-KMI imports, `0` CRC mismatches).
> - **Auto Multi-zRAM + Writeback in Kernel Space:** ships Zenith's patched `zram.ko` ([`mk-zram-aurora.py`](techpack/samsung/oneui/zram/mk-zram-aurora.py), `CONFIG_ZRAM_MULTI_COMP=y` + `CONFIG_ZRAM_WRITEBACK=y` + `CONFIG_ZRAM_ANDROID_IOCTL=y`) which automatically registers **`zstd` as `recomp_algorithm` (`priority=1`)** alongside primary **`lz4`** and runs background huge + 9-minute idle page recompression natively — zero root or userspace modules required.
> - **Out-of-Tree KMI-Clean Filesystems & SoC Helpers:** ships **`exfat_aurora.ko`** (high-speed exFAT directory readahead + `blk_start_plug` with 6.18 VFS KMI shim), **`ntfs3.ko`**, **`sdfat.ko`** (6.18 `fs_context` alias), and KMI-clean **`msm_memshare.ko`**.
> - **Bootargs Mirroring (`a52sxq_dsp_boot.ko`):** mirrors `/chosen/bootargs` `androidboot.*` parameters into `/firmware/android` during `first_stage_init` so Samsung's ~3.2 KiB ABL cmdline is preserved even on third-party GKI images with `COMMAND_LINE_SIZE=2048`.
> - **Stock-Clean Kernel Version String:** reports `6.18.39-android17-Zenith-v1.0-g<hash>-4k` in *Settings → About phone → Software information*.
>
> **Note on KernelSU LKM & Third-Party `android17-6.18` GKI Images:**
> - Google bumped `android17-6.18` to **KMI generation 6** in `6.18.39` (+64 bytes in `struct task_struct`, moving `task_struct->pid` from `0x718` to `0x758`). Older prebuilt LKMs compiled against `6.18.32` (such as the bundled LKM inside `KernelSU v3.3.2` Manager APK) will panic if patched manually via the app; use the [**`oneui-ksu`**](https://github.com/eversonsouzz/Zenith-Kernel/tree/oneui-ksu) branch, which compiles official **KernelSU `v3.3.2` (`32767`)** directly against Zenith's `6.18.39` KMI 6 headers and pre-patches `boot.img` automatically.

## Branches

| Branch | Target ROM | Packaging & Features | KMI Audit (`abi.stg`) | Status |
| --- | --- | --- | --- | --- |
| [**`oneui`**](https://github.com/eversonsouzz/Zenith-Kernel/tree/oneui) *(default)* | Samsung One UI (One UI 8 / 9, UN1CA, stock-based) | Direct TWRP zip (`boot.img`, `vendor_boot.img`, `dtbo.img`) + One UI compat + Auto Multi-zRAM (`lz4` + `zstd`) | **100% strict `android17-6.18` KMI 6** | **Verified booting & stable** on Galaxy A73 5G |
| [**`oneui-ksu`**](https://github.com/eversonsouzz/Zenith-Kernel/tree/oneui-ksu) | Samsung One UI (One UI 8 / 9, UN1CA, stock-based) | Pre-patched official **KernelSU `v3.3.2` LKM** (compiled for `6.18.39` KMI 6) + **Adreno 642L GPU OC/UV** (`560/500/380/315/220 MHz`, max DDR bus, SSRM compat) + Auto Multi-zRAM | **100% strict `android17-6.18` KMI 6** | **Active** — One UI + KMI 6 KSU LKM + GPU OC/UV |
| [**`aosp`**](https://github.com/eversonsouzz/Zenith-Kernel/tree/aosp) | AOSP / LineageOS (`sm7325`, Android 16 / 17) | Direct TWRP zip + AOSP `fstab.qcom` + LineageOS UDFPS/FOD + AOD DT2W fix + Auto Multi-zRAM | **100% strict `android17-6.18` KMI 6** | **Active** — AOSP / LineageOS |
| [**`aosp-ksu`**](https://github.com/eversonsouzz/Zenith-Kernel/tree/aosp-ksu) | AOSP / LineageOS (`sm7325`, Android 16 / 17) | Pre-patched official **KernelSU `v3.3.2` LKM** (`6.18.39` KMI 6) + **Adreno 642L GPU OC/UV** (`560/500/380/315/220 MHz`, max DDR) + UDFPS/FOD + Auto Multi-zRAM | **100% strict `android17-6.18` KMI 6** | **Active** — AOSP + KMI 6 KSU LKM + GPU OC/UV |

## Guides & Documentation

Complete step-by-step engineering guides covering the Linux 6.18.39 bring-up roadmap, GKI 2.0 architecture, how Samsung One UI 8/9 & optical fingerprint biometrics work stably on Linux 6.18, `build.sh` stages, A73 DTS inventory, One UI vs AOSP differences, manual builds, and on-device debugging:

- **English:** [`docs/GUIDE_EN.md`](docs/GUIDE_EN.md)
- **Português-BR:** [`docs/GUIA_PT_BR.md`](docs/GUIA_PT_BR.md)
- **Español:** [`docs/GUIA_ES.md`](docs/GUIA_ES.md)
- **Deutsch (German):** [`docs/GUIDE_DE.md`](docs/GUIDE_DE.md)
- **Հայերեն (Armenian):** [`docs/GUIDE_HY.md`](docs/GUIDE_HY.md)
- **العربية (Arabic):** [`docs/GUIDE_AR.md`](docs/GUIDE_AR.md)
- **中文 (Chinese):** [`docs/GUIDE_ZH.md`](docs/GUIDE_ZH.md)
- **日本語 (Japanese):** [`docs/GUIDE_JA.md`](docs/GUIDE_JA.md)

## Hardware Support

| Subsystem | Components | Notes |
| --- | --- | --- |
| **SoC & Scheduler** | SM7325 (`yupik` / QCM6490 ported to Linux 6.18), WALT, LPM, Bus-DCVS | `android_arch_task_struct_size=512`, Zenith scheduler/thermal tuning, `CONFIG_THERMAL_STATISTICS=y` |
| **Display** | MSM DRM + 4 A73 AMOLED panels + `lcd` + `sec_panel_notifier_v2` | 120 Hz VRR, panel variant auto-select, `FOD_PRESSED_LAYER_ZORDER` + `fod_dim_layer` + optical `finger_mask` HBM |
| **Touch & Haptics** | `sec_core`, Synaptics S3908, `sec_vibrator`, `dc_vibrator` | Multi-panel firmware selection via ABL cmdline + VBUS charger noise rejection |
| **Fingerprint** | Goodix GW9558X optical UDFPS | Under-display optical fingerprint with HBM mask & legacy 5.4 TrustZone bridge |
| **Power & Thermal** | S2MU106 (MFD, charger, fuelgauge, MUIC, USB-PD, LEDs), SM5451, `sec-battery`, `sec_thermistor` | Exposes Samsung sysfs/hwmon plus standard `ap-therm`, `pa-therm`, and `wf-therm` thermal zones |
| **Audio** | Bolero + Q6/ADSP + Cirrus Logic CS35L41 stereo amps + `sec_audio_sysfs` | VoIP PCM queue bounds `2..10` + KMI-clean standard PCM channel maps |
| **Camera** | Spectra (ported to 6.18) + A73 108MP / OIS / 6-sensor config + `s2mpb03` + `i2c-gpio` | Full A73 `a73xq_camera_conf.h` camera stack |
| **Video & Graphics** | Adreno 642L KGSL + Venus/iris2 V4L2 (`msm-vidc`) | Split `.mdt` Venus firmware loader; `560 MHz` OC/UV + enlarged mempools + SSRM compat on `oneui-ksu` |
| **Connectivity & Storage** | WCN6750 (`qcacld-3.0`, `icnss2`, BT), DataIPA/RMNET, `dev_ril_bridge`, NXP PN547 NFC, `sdhci-msm` | Full Dual-SIM RIL/5G, Wi-Fi 6 (unlocked 5 GHz + Hotspot concurrency), Bluetooth, NFC, UFS inline crypto (`ICE_RAW=1`), and fast exFAT/NTFS |
| **Memory** | Auto Multi-zRAM (`lz4` primary + `zstd` secondary + `writeback`) | Automatic kernel-space `zstd` setup & 9-min huge/idle background recompression |

## Kernel Configuration

Zenith Kernel follows the Android 17 GKI 6.18 layout (base `gki_defconfig` + vendor fragments) instead of a monolithic board defconfig:

| Stage | Configs | Purpose |
| --- | --- | --- |
| **GKI `Image`** (`out/gki`) | [`gki_defconfig`](arch/arm64/configs/gki_defconfig) + [`vendor/a73xq_gki.fragment`](arch/arm64/configs/vendor/a73xq_gki.fragment) | Clean Android 17 GKI 6.18 kernel image (`-Zenith` localversion, LZ4 default ZRAM, `CONFIG_THERMAL_STATISTICS`) |
| **SoC & Vendor Modules** (`out/lahaina`) | [`gki_defconfig`](arch/arm64/configs/gki_defconfig) + [`vendor/a73xq_gki.fragment`](arch/arm64/configs/vendor/a73xq_gki.fragment) + [`vendor/lahaina_perf.fragment`](arch/arm64/configs/vendor/lahaina_perf.fragment) + `KCONFIG_EXT_PREFIX=techpack/qcom-soc/` | SM7325 (`yupik`/`lahaina`) SoC modules and out-of-tree `techpack/` drivers |

## Repository Layout

```
.
├── arch/arm64/
│   ├── boot/dts/
│   │   ├── vendor/              # Qualcomm SM7325 / yupik (QCM6490) base devicetree
│   │   └── samsung/a73xq/       # All Galaxy A73 5G DTS/DTSI overlays
│   └── configs/vendor/          # a73xq_gki.fragment + lahaina_perf.fragment
├── drivers/, kernel/, mm/, net/, fs/, include/, ...   # Linux 6.18.39 ACK (android17-6.18-2026-12_r4, KMI 6)
├── techpack/
│   ├── qcom-soc/                # SM7325 SoC drivers ported to Linux 6.18
│   ├── display/                 # MSM DRM + Samsung 4 A73 AMOLED panels + lcd + notifier
│   ├── mm-drivers/              # hw_fence, sync_fence, msm_ext_display
│   ├── graphics/                # Adreno 642L KGSL (560 MHz OC/UV + SSRM compat on oneui-ksu)
│   ├── video/                   # Venus/iris2 V4L2 (msm-vidc)
│   ├── camera/                  # Spectra + A73 108MP/OIS/6-sensor config (ported to 6.18)
│   ├── audio/                   # Bolero + Q6/ADSP + Cirrus Logic CS35L41 stereo amps
│   ├── wlan/                    # WCN6750 qcacld-3.0 + icnss2 + BT + subsys_compat
│   ├── data/                    # dataipa + datarmnet + datarmnet-ext + modem-guard + drb
│   ├── secure/                  # securemsm + ioncompat + frpc-adsprpc
│   └── samsung/                 # A73 Samsung drivers (S2MU106, SM5451, Synaptics S3908,
│                                #   Goodix GW9558X, NXP PN547, vibrator, sensors, compat, oneui)
├── docs/                        # Complete bring-up & build guides (EN, PT-BR, ES, DE, HY, AR, ZH, JA)
├── scripts/aurora/              # Packaging, KMI auditors, DTB/thermal fixups, a52boot, ABL libufdt checker
├── build.sh                     # Unified single-command build script (outputs to out-zenith/)
└── .github/workflows/build.yml  # Self-contained GitHub Actions CI with per-stage git-tree caching
```

## Building

Requires AOSP Clang **`clang-r596125`** (LLVM 22.0.2) + `clang-r584948c/lib` (`LIBCLANG_PATH`), AOSP Rust **`1.91.1.p4`** (`main-kernel-2026`), **`bindgen 0.72.1`**, **`pahole >= 1.29`**, and standard kernel host tools (`dtc`, `fdtoverlay`, `lz4`, `cpio`, `python3`).

```bash
# Full build + flashable TWRP zip (One UI):
FLAVOR=oneui ./build.sh all

# Full build + flashable TWRP zip (AOSP / LineageOS):
FLAVOR=aosp ./build.sh all

# Incremental module rebuild + zip:
./build.sh oneui zip
```

## CI & Artifacts

Every push to [`oneui`](https://github.com/eversonsouzz/Zenith-Kernel/tree/oneui), [`aosp`](https://github.com/eversonsouzz/Zenith-Kernel/tree/aosp), [`oneui-ksu`](https://github.com/eversonsouzz/Zenith-Kernel/tree/oneui-ksu), or [`aosp-ksu`](https://github.com/eversonsouzz/Zenith-Kernel/tree/aosp-ksu) (or manual `workflow_dispatch`) runs [`.github/workflows/build.yml`](.github/workflows/build.yml) with per-stage git-tree caching (`gki`, `base`, and 14 module stages) and uploads the flashable TWRP zip (`Zenith-Kernel-v1.0-*.zip`) to **GitHub Actions Artifacts**, **Gofile** (direct link in the job summary), and **GitHub Releases** (when `publish_release` is enabled).

## Credits

- [**@kusti420**](https://github.com/kusti420) — SM7325 / Galaxy A52s 5G (`a52sxq`) GKI bring-up foundation & `a52*` / `a52sxq*` components
- [**@Simon1511**](https://github.com/Simon1511) — LineageOS `sm7325` / `a73xq` AOSP kernel & UDFPS/HBM adaptations
- [**@OmarAlsmehan**](https://github.com/OmarAlsmehan) — Nova-Kernel SM7325 reference
- [**@utkustnr**](https://github.com/utkustnr) — MCK reference
- [**@salvogiangri**](https://github.com/salvogiangri) — UN1CA
- [**@eversonsouzz**](https://github.com/eversonsouzz) — Zenith Kernel & Aurora Kernel Galaxy A73 5G (`a73xq`) port, Linux 6.18 migration & maintenance
