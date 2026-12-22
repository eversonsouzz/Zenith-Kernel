# SPDX-License-Identifier: GPL-2.0

ccflags-y += -I$(src)

obj-$(CONFIG_TYPEC_MUX_PS883X) += ps883x.o

obj-$(CONFIG_TYPEC_MUX_NB7VPQ904M) += nb7vpq904m.o


# aurora-618: keep missing-prototypes/declarations and clang-22 uninitialized-const-pointer non-fatal
ccflags-y += -Wno-error=missing-prototypes -Wno-error=missing-declarations $(call cc-option,-Wno-error=uninitialized-const-pointer)
