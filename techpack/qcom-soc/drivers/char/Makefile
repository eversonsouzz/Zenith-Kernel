# SPDX-License-Identifier: GPL-2.0

ccflags-y += -I$(src)
ccflags-y += -I$(srctree)/drivers/char

obj-$(CONFIG_MSM_RDBG) += rdbg.o

obj-$(CONFIG_VIRTIO_CONSOLE) += virtio_console.o


# aurora-618: keep missing-prototypes/declarations and clang-22 uninitialized-const-pointer non-fatal
ccflags-y += -Wno-error=missing-prototypes -Wno-error=missing-declarations $(call cc-option,-Wno-error=uninitialized-const-pointer)
