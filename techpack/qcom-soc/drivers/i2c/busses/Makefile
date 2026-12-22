# SPDX-License-Identifier: GPL-2.0

ccflags-y += -I$(src)

obj-$(CONFIG_I2C_MSM_GENI) += i2c-msm-geni.o

obj-$(CONFIG_I2C_QCOM_GENI_MSM) += i2c-qcom-geni-msm.o

obj-$(CONFIG_I2C_QCOM_GENI) += i2c-qcom-geni.o

obj-$(CONFIG_I2C_VIRTIO) += i2c-virtio.o


# aurora-618: keep missing-prototypes/declarations and clang-22 uninitialized-const-pointer non-fatal
ccflags-y += -Wno-error=missing-prototypes -Wno-error=missing-declarations $(call cc-option,-Wno-error=uninitialized-const-pointer)
