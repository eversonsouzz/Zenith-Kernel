# SPDX-License-Identifier: GPL-2.0

ccflags-y += -I$(src)

# aurora-618: dropped on 6.18
# obj-$(CONFIG_QCOM_SHOW_RESUME_IRQ) += msm_show_resume_irq.o

obj-$(CONFIG_QCOM_PDC) += qcom-pdc.o

obj-$(CONFIG_MPM_LEGACY) += qcom-mpm.o


# aurora-618: keep missing-prototypes/declarations and clang-22 uninitialized-const-pointer non-fatal
ccflags-y += -Wno-error=missing-prototypes -Wno-error=missing-declarations $(call cc-option,-Wno-error=uninitialized-const-pointer)
