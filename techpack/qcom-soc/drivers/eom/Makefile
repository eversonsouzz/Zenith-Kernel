# SPDX-License-Identifier: GPL-2.0

ccflags-y += -I$(src)

obj-$(CONFIG_EOM_MSM) += eom_driver.o
eom_driver-objs += phy_core.o eom_driver.o buffer_manager.o
eom_driver-$(CONFIG_ARCH_CANOE) += pcie_eom_canoe_phy.o
eom_driver-$(CONFIG_ARCH_SERAPH) += pcie_eom_seraph_phy.o
eom_driver-$(CONFIG_ARCH_X1E80100) += pcie_eom_hamoa_phy.o


# aurora-618: keep missing-prototypes/declarations and clang-22 uninitialized-const-pointer non-fatal
ccflags-y += -Wno-error=missing-prototypes -Wno-error=missing-declarations $(call cc-option,-Wno-error=uninitialized-const-pointer)
