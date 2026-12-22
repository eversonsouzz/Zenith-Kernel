# SPDX-License-Identifier: GPL-2.0
obj-$(CONFIG_REGULATOR_S2MPB03) += s2mpb03.o


ccflags-$(CONFIG_REGULATOR_DEBUG) += -DDEBUG


# aurora-618: keep missing-prototypes/declarations and clang-22 uninitialized-const-pointer non-fatal
ccflags-y += -Wno-error=missing-prototypes -Wno-error=missing-declarations $(call cc-option,-Wno-error=uninitialized-const-pointer)
