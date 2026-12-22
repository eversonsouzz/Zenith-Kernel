# SPDX-License-Identifier: GPL-2.0

ccflags-y += -I$(src)

obj-$(CONFIG_INPUT_PM8941_PWRKEY) += pm8941-pwrkey.o

obj-$(CONFIG_INPUT_QCOM_HV_HAPTICS) += qcom-hv-haptics.o


# aurora-618: keep missing-prototypes/declarations and clang-22 uninitialized-const-pointer non-fatal
ccflags-y += -Wno-error=missing-prototypes -Wno-error=missing-declarations $(call cc-option,-Wno-error=uninitialized-const-pointer)
