#!/usr/bin/env python3
"""Prepare a strict Android 17 (6.18) KMI-clean out-of-tree msm_memshare.ko
without touching techpack/qcom-soc (preserving cached GKI/SoC stages).
Replaces trimmed __root_device_register / root_device_unregister with device_register / device_unregister.
"""
import os
import re
import shutil
import sys


def patch_once(path, old, new):
    txt = open(path).read()
    cnt = txt.count(old)
    assert cnt == 1, f"{os.path.basename(path)}: expected 1 match, got {cnt} for:\n{old}"
    open(path, "w").write(txt.replace(old, new, 1))


def main():
    src_dir, dst_dir, kbuild_src = sys.argv[1], sys.argv[2], sys.argv[3]
    if os.path.exists(dst_dir):
        shutil.rmtree(dst_dir)
    os.makedirs(dst_dir)

    for fn in ("msm_memshare.c", "msm_memshare.h", "heap_mem_ext_v01.h"):
        shutil.copy2(os.path.join(src_dir, fn), dst_dir)
    shutil.copy2(kbuild_src, os.path.join(dst_dir, "Kbuild"))

    c_file = os.path.join(dst_dir, "msm_memshare.c")
    txt = open(c_file).read()
    txt, n_reg = re.subn(r"\broot_device_register\(", "zenith_root_dev_register(", txt)
    txt, n_unreg = re.subn(r"\broot_device_unregister\(", "zenith_root_dev_unregister(", txt)
    assert n_reg >= 1 and n_unreg >= 1, f"unexpected counts: reg={n_reg}, unreg={n_unreg}"
    open(c_file, "w").write(txt)

    patch_once(
        c_file,
        "static struct qmi_handle *mem_share_svc_handle;\n",
        "static void zenith_root_dev_release(struct device *dev)\n"
        "{\n"
        "\tkfree(dev);\n"
        "}\n\n"
        "static struct device *zenith_root_dev_register(const char *name)\n"
        "{\n"
        "\tstruct device *dev;\n"
        "\tint err;\n\n"
        "\tif (!name)\n"
        "\t\treturn ERR_PTR(-ENOMEM);\n"
        "\tdev = kzalloc(sizeof(*dev), GFP_KERNEL);\n"
        "\tif (!dev)\n"
        "\t\treturn ERR_PTR(-ENOMEM);\n"
        "\terr = dev_set_name(dev, \"%s\", name);\n"
        "\tif (err) {\n"
        "\t\tkfree(dev);\n"
        "\t\treturn ERR_PTR(err);\n"
        "\t}\n"
        "\tdev->release = zenith_root_dev_release;\n"
        "\terr = device_register(dev);\n"
        "\tif (err) {\n"
        "\t\tput_device(dev);\n"
        "\t\treturn ERR_PTR(err);\n"
        "\t}\n"
        "\treturn dev;\n"
        "}\n\n"
        "static void zenith_root_dev_unregister(struct device *dev)\n"
        "{\n"
        "\tif (dev)\n"
        "\t\tdevice_unregister(dev);\n"
        "}\n\n"
        "static struct qmi_handle *mem_share_svc_handle;\n",
    )
    print(f"Prepared KMI-safe msm_memshare sources in {dst_dir} (reg={n_reg}, unreg={n_unreg})")


if __name__ == "__main__":
    main()
