# SPDX-License-Identifier: GPL-2.0

ccflags-y += -I$(src)

obj-$(CONFIG_MHI_BUS) += mhi.o
mhi-objs += boot.o init.o main.o pm.o
mhi-$(CONFIG_MHI_BUS_MISC) += misc.o
mhi-$(CONFIG_MHI_BUS_DEBUG) += debugfs.o


# aurora-618: keep missing-prototypes/declarations and clang-22 uninitialized-const-pointer non-fatal
ccflags-y += -Wno-error=missing-prototypes -Wno-error=missing-declarations $(call cc-option,-Wno-error=uninitialized-const-pointer)
