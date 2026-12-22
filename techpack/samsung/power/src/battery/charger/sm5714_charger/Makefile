obj-$(CONFIG_CHARGER_SM5714)	+= sm5714-charger.o
sm5714-charger-$(CONFIG_CHARGER_SM5714) += sm5714_charger.o sm5714_charger_oper.o

ccflags-y := -Wformat

# aurora-618: keep missing-prototypes/declarations and clang-22 uninitialized-const-pointer non-fatal
ccflags-y += -Wno-error=missing-prototypes -Wno-error=missing-declarations $(call cc-option,-Wno-error=uninitialized-const-pointer)
