# SPDX-License-Identifier: GPL-2.0

ccflags-y += -I$(src)

obj-$(CONFIG_MMC_CQHCI) += cqhci.o
cqhci-objs += cqhci-core.o
cqhci-$(CONFIG_MMC_CRYPTO) += cqhci-crypto.o
cqhci-$(CONFIG_MMC_CRYPTO_QTI) += cqhci-crypto-qti.o

obj-$(CONFIG_MMC_SDHCI_MSM) += sdhci-msm.o


# aurora-618: keep missing-prototypes/declarations and clang-22 uninitialized-const-pointer non-fatal
ccflags-y += -Wno-error=missing-prototypes -Wno-error=missing-declarations $(call cc-option,-Wno-error=uninitialized-const-pointer)
