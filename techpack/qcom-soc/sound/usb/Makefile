# SPDX-License-Identifier: GPL-2.0

ccflags-y += -I$(src)

obj-$(CONFIG_SND_USB_AUDIO_QMI) += snd-usb-audio-qmi.o
snd-usb-audio-qmi-objs += usb_audio_qmi_svc.o usb_audio_qmi_v01.o


# aurora-618: keep missing-prototypes/declarations and clang-22 uninitialized-const-pointer non-fatal
ccflags-y += -Wno-error=missing-prototypes -Wno-error=missing-declarations $(call cc-option,-Wno-error=uninitialized-const-pointer)
