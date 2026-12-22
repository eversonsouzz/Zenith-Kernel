# SPDX-License-Identifier: GPL-2.0

ccflags-y += -I$(src)

obj-$(CONFIG_QMSGQ) += af_qmsgq.o
af_qmsgq-objs += af_qmsgq.o qmsgq_transport.o

obj-$(CONFIG_QMSGQ_GUNYAH) += qmsgq_gunyah.o


# aurora-618: keep missing-prototypes/declarations and clang-22 uninitialized-const-pointer non-fatal
ccflags-y += -Wno-error=missing-prototypes -Wno-error=missing-declarations $(call cc-option,-Wno-error=uninitialized-const-pointer)
