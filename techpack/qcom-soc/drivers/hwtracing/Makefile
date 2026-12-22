# SPDX-License-Identifier: GPL-2.0


# Subdirectories
obj-y += coresight/
obj-y += stm/


# aurora-618: keep missing-prototypes/declarations and clang-22 uninitialized-const-pointer non-fatal
ccflags-y += -Wno-error=missing-prototypes -Wno-error=missing-declarations $(call cc-option,-Wno-error=uninitialized-const-pointer)
