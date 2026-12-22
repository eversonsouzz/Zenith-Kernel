# SPDX-License-Identifier: GPL-2.0

ccflags-y += -I$(src)

# Subdirectories
obj-y += qcom/

obj-$(CONFIG_QTI_BATTERY_CHARGER) += qti-battery-charger.o
qti-battery-charger-objs += qti_battery_charger.o qti_charger_boost_lib.o qti_typec_class.o

obj-$(CONFIG_BATTERY_MAX1720X) += max1720x_battery.o


# aurora-618: keep missing-prototypes/declarations and clang-22 uninitialized-const-pointer non-fatal
ccflags-y += -Wno-error=missing-prototypes -Wno-error=missing-declarations $(call cc-option,-Wno-error=uninitialized-const-pointer)
