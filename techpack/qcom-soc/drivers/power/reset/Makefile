# SPDX-License-Identifier: GPL-2.0

ccflags-y += -I$(src)

obj-$(CONFIG_POWER_RESET_QCOM_DOWNLOAD_MODE) += qcom-dload-mode.o

obj-$(CONFIG_POWER_RESET_QCOM_PON) += qcom-pon.o

obj-$(CONFIG_POWER_RESET_QCOM_REBOOT_REASON) += qcom-reboot-reason.o

obj-$(CONFIG_REBOOT_MODE) += reboot-mode.o

obj-$(CONFIG_POWER_RESET_QCOM) += msm-poweroff.o

obj-$(CONFIG_POWER_RESET_QCOM_VM) += msm-vm-poweroff.o


# aurora-618: keep missing-prototypes/declarations and clang-22 uninitialized-const-pointer non-fatal
ccflags-y += -Wno-error=missing-prototypes -Wno-error=missing-declarations $(call cc-option,-Wno-error=uninitialized-const-pointer)
