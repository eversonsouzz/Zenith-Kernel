# SPDX-License-Identifier: GPL-2.0

ccflags-y += -I$(src)

obj-$(CONFIG_PCS_XPCS) += pcs-xpcs.o
pcs-xpcs-objs += pcs-xpcs-plat.o pcs-xpcs-nxp.o pcs-xpcs-wx.o pcs-xpcs.o

obj-$(CONFIG_PCS_QCOM) += pcs-xpcs-qcom.o


# aurora-618: keep missing-prototypes/declarations and clang-22 uninitialized-const-pointer non-fatal
ccflags-y += -Wno-error=missing-prototypes -Wno-error=missing-declarations $(call cc-option,-Wno-error=uninitialized-const-pointer)
