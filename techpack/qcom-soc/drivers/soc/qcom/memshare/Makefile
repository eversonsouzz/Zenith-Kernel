# SPDX-License-Identifier: GPL-2.0

ccflags-y += -I$(src)

obj-$(CONFIG_MEM_SHARE_QMI_SERVICE) += heap_mem_ext_v01.o

obj-$(CONFIG_MEM_SHARE_QMI_SERVICE) += msm_memshare.o


# aurora-618: keep missing-prototypes/declarations and clang-22 uninitialized-const-pointer non-fatal
ccflags-y += -Wno-error=missing-prototypes -Wno-error=missing-declarations $(call cc-option,-Wno-error=uninitialized-const-pointer)
