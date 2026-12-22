# SPDX-License-Identifier: GPL-2.0

ccflags-y += -I$(src)

obj-$(CONFIG_QCOM_PIL_INFO) += qcom_pil_info.o

obj-$(CONFIG_QCOM_Q6V5_COMMON) += qcom_q6v5.o

obj-$(CONFIG_QCOM_Q6V5_PAS) += qcom_q6v5_pas.o

obj-$(CONFIG_QCOM_SPSS) += qcom_spss.o

obj-$(CONFIG_QCOM_SYSMON) += qcom_sysmon.o

obj-$(CONFIG_QCOM_RPROC_COMMON) += rproc_qcom_common.o
rproc_qcom_common-objs += qcom_common.o qcom_tracepoints.o

obj-$(CONFIG_QCOM_RPROC_SLATE)               += qcom_rproc_slate.o


# aurora-618: keep missing-prototypes/declarations and clang-22 uninitialized-const-pointer non-fatal
ccflags-y += -Wno-error=missing-prototypes -Wno-error=missing-declarations $(call cc-option,-Wno-error=uninitialized-const-pointer)
