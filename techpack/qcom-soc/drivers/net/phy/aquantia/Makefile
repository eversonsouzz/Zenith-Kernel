# SPDX-License-Identifier: GPL-2.0

ccflags-y += -I$(src)

# aurora-618: dropped on 6.18
# obj-$(CONFIG_AQUANTIA_PHY) += aquantia.o
aquantia-objs += ../../../../lib/crc-itu-t.o aquantia_main.o aquantia_firmware.o aquantia_leds.o


# aurora-618: keep missing-prototypes/declarations and clang-22 uninitialized-const-pointer non-fatal
ccflags-y += -Wno-error=missing-prototypes -Wno-error=missing-declarations $(call cc-option,-Wno-error=uninitialized-const-pointer)
