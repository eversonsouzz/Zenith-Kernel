# SPDX-License-Identifier: GPL-2.0

ccflags-y += -I$(src)

obj-$(CONFIG_MHI_SATELLITE) += mhi_dev_satellite.o
mhi_dev_satellite-objs += mhi_satellite.o

obj-$(CONFIG_MHI_UCI) += mhi_dev_uci.o
mhi_dev_uci-objs += mhi_uci.o


# aurora-618: keep missing-prototypes/declarations and clang-22 uninitialized-const-pointer non-fatal
ccflags-y += -Wno-error=missing-prototypes -Wno-error=missing-declarations $(call cc-option,-Wno-error=uninitialized-const-pointer)
