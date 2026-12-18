#pragma once
// Rev B proposal only. Both LR1121s have full RF paths for band scanning.
#ifndef DEVICE_NAME
#define DEVICE_NAME "Ewing Dual LR1121 RX"
#endif
#define BLRS_DUAL_LR1121_RX 1
#define GPIO_PIN_SCK PA5
#define GPIO_PIN_MISO PA6
#define GPIO_PIN_MOSI PA7
#define GPIO_PIN_NSS PA4
#define GPIO_PIN_RST PB3
#define GPIO_PIN_BUSY PB4
#define GPIO_PIN_DIO1 PA10  // LR1121 DIO9, EXTI10
#define GPIO_PIN_NSS_2 PA8
#define GPIO_PIN_RST_2 PA15
#define GPIO_PIN_BUSY_2 PA11
#define GPIO_PIN_DIO1_2 PA9 // LR1121 DIO9, EXTI9
#define GPIO_PIN_RCSIGNAL_RX PB7
#define GPIO_PIN_RCSIGNAL_TX PB6
#define GPIO_PIN_LED_RED PB0
#define GPIO_LED_RED_INVERTED 0
#define USE_HARDWARE_DCDC
// DIO5 powers BGS12WN6, DIO6 selects RF1 (RX) or RF2 (HP TX).
#define LR1121_RFSW_CTRL_COUNT 8
#ifdef __cplusplus
static constexpr unsigned char ewingRfSwitch[8] = {3,0,1,0,3,0,0,0};
#define LR1121_RFSW_CTRL ewingRfSwitch
#endif
// Initial bench settings only. Verify conducted levels on both ports.
#define POWER_OUTPUT_FIXED 10
#define BLRS_FIXED_HIGH_BAND_DBM 10
