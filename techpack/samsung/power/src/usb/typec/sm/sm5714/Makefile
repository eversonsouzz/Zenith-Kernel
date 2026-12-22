#
# Makefile for sm5714 devices
#
subdir-ccflags-y := -Wformat
obj-$(CONFIG_PDIC_SM5714)		+= pdic_sm5714.o
pdic_sm5714-y		:= sm5714_typec.o sm5714_policy.o sm5714_pd.o

# aurora-618: keep missing-prototypes/declarations and clang-22 uninitialized-const-pointer non-fatal
ccflags-y += -Wno-error=missing-prototypes -Wno-error=missing-declarations $(call cc-option,-Wno-error=uninitialized-const-pointer)
