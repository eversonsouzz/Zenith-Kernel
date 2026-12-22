# SPDX-License-Identifier: GPL-2.0

ccflags-y += -I$(src)

obj-$(CONFIG_QCOM_LLCC_PMU) += qcom_llcc_pmu.o

obj-$(CONFIG_ARM_SMMU_PMU) += arm_smmu_pmu.o

obj-$(CONFIG_MSM_DWC_PCIE_PMU) += dwc_pcie_pmu.o


# aurora-618: keep missing-prototypes/declarations and clang-22 uninitialized-const-pointer non-fatal
ccflags-y += -Wno-error=missing-prototypes -Wno-error=missing-declarations $(call cc-option,-Wno-error=uninitialized-const-pointer)
