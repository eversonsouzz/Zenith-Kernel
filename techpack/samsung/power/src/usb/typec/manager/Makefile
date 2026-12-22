#
# Makefile for usb typec manager drivers
#
subdir-ccflags-y := -Wformat
obj-$(CONFIG_USB_TYPEC_MANAGER_NOTIFIER)	+= usb_typec_manager.o
usb_typec_manager-y				:= usb_typec_manager_notifier.o
usb_typec_manager-$(CONFIG_USB_HW_PARAM)	+= usb_typec_manager_hwparam.o

ifeq ($(CONFIG_SEC_KUNIT), y)
ifeq ($(CONFIG_UML), y)
obj-$(CONFIG_SEC_KUNIT) += kunit_test/
else
obj-$(CONFIG_USB_TYPEC_MANAGER_NOTIFIER_TEST)    += kunit_test/usb_typec_manager_notifier_test.o
endif
GCOV_PROFILE_usb_typec_manager_notifier.o := $(CONFIG_SEC_KUNIT)
endif

obj-$(CONFIG_IF_CB_MANAGER)			+= if_cb_manager.o


# aurora-618: keep missing-prototypes/declarations and clang-22 uninitialized-const-pointer non-fatal
ccflags-y += -Wno-error=missing-prototypes -Wno-error=missing-declarations $(call cc-option,-Wno-error=uninitialized-const-pointer)
