# SPDX-License-Identifier: GPL-2.0

ccflags-y += -I$(src)

obj-$(CONFIG_USB_PD_POLICY) += usbpd.o
usbpd-objs += policy_engine.o

obj-$(CONFIG_QPNP_USB_PDPHY) += qpnp-pdphy.o


# aurora-618: keep missing-prototypes/declarations and clang-22 uninitialized-const-pointer non-fatal
ccflags-y += -Wno-error=missing-prototypes -Wno-error=missing-declarations $(call cc-option,-Wno-error=uninitialized-const-pointer)
