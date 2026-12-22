subdir-ccflags-y := -Wformat
obj-$(CONFIG_MFD_SM5714)	+= mfd_sm5714.o
mfd_sm5714-y			:= sm5714_core.o sm5714-irq.o


# aurora-618: keep missing-prototypes/declarations and clang-22 uninitialized-const-pointer non-fatal
ccflags-y += -Wno-error=missing-prototypes -Wno-error=missing-declarations $(call cc-option,-Wno-error=uninitialized-const-pointer)
