# SPDX-License-Identifier: GPL-2.0

ccflags-y += -I$(src)

# Subdirectories
obj-y += isl97900_led/
obj-y += lkdtm/

obj-$(CONFIG_QSEECOM_PROXY) += qseecom_proxy.o

obj-$(CONFIG_BOOTMARKER_PROXY) += bootmarker_proxy.o

obj-$(CONFIG_QTI_FASTRPC) += frpc-adsprpc.o
frpc-adsprpc-objs += fastrpc.o


# aurora-618: keep missing-prototypes/declarations and clang-22 uninitialized-const-pointer non-fatal
ccflags-y += -Wno-error=missing-prototypes -Wno-error=missing-declarations $(call cc-option,-Wno-error=uninitialized-const-pointer)
