obj-$(CONFIG_FUELGAUGE_SM5714)		+= sm5714_fuelgauge.o

ccflags-y := -Wformat

# aurora-618: keep missing-prototypes/declarations and clang-22 uninitialized-const-pointer non-fatal
ccflags-y += -Wno-error=missing-prototypes -Wno-error=missing-declarations $(call cc-option,-Wno-error=uninitialized-const-pointer)
