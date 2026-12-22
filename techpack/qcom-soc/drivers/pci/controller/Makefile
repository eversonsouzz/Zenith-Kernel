# SPDX-License-Identifier: GPL-2.0

ccflags-y += -I$(src)

# aurora-618: dropped on 6.18
# obj-$(CONFIG_PCI_MSM) += pci-msm-drv.o
pci-msm-drv-objs += pci-msm-msi.o pci-msm.o

obj-$(CONFIG_PCIE_QCOM_ECAM) += pcie-qcom-ecam.o


# aurora-618: keep missing-prototypes/declarations and clang-22 uninitialized-const-pointer non-fatal
ccflags-y += -Wno-error=missing-prototypes -Wno-error=missing-declarations $(call cc-option,-Wno-error=uninitialized-const-pointer)
