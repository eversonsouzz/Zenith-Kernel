# SPDX-License-Identifier: GPL-2.0

ccflags-y += -I$(src)

cfg80211-tests-y += module.o fragmentation.o scan.o util.o chan.o

obj-$(CONFIG_CFG80211_KUNIT_TEST) += cfg80211-tests.o

# aurora-618: keep missing-prototypes/declarations and clang-22 uninitialized-const-pointer non-fatal
ccflags-y += -Wno-error=missing-prototypes -Wno-error=missing-declarations $(call cc-option,-Wno-error=uninitialized-const-pointer)
