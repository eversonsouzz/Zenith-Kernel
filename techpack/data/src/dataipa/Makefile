# SPDX-License-Identifier: GPL-2.0-only

obj-$(CONFIG_ARCH_QCOM) += drivers/platform/msm/

# aurora-618: keep missing-prototypes/declarations and clang-22 uninitialized-const-pointer non-fatal
ccflags-y += -Wno-error=missing-prototypes -Wno-error=missing-declarations $(call cc-option,-Wno-error=uninitialized-const-pointer)
