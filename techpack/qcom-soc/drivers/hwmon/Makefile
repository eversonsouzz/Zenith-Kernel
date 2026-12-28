# SPDX-License-Identifier: GPL-2.0

ccflags-y += -I$(src)

# Linux 6.18.32 (KMI 5) gki_defconfig leaves CONFIG_HWMON unset; build hwmon.ko from 6.18 drivers/hwmon/hwmon.c
obj-$(CONFIG_HWMON) += hwmon.o

obj-$(CONFIG_SENSORS_QTI_AMOLED_ECM) += qti_amoled_ecm.o

obj-$(CONFIG_SENSORS_QTI_BTL) += qti_btl.o


# aurora-618: keep missing-prototypes/declarations and clang-22 uninitialized-const-pointer non-fatal
ccflags-y += -Wno-error=missing-prototypes -Wno-error=missing-declarations $(call cc-option,-Wno-error=uninitialized-const-pointer)
