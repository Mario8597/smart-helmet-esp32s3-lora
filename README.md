
# Smart Helmet for Underground Mining

## Project Overview

This repository contains the node-side firmware and technical documentation for a smart helmet prototype designed for underground mining environments. The system uses an ESP32-S3 microcontroller and LoRa communication to transmit sensor measurements and fall-detection status.

The firmware integrates the following sensors and modules:

- MPU6050 inertial measurement unit (IMU).
- BMP280 barometric pressure sensor.
- AHT20 temperature and humidity sensor.
- VL53L0X time-of-flight distance sensor.
- MQ-7 gas sensor.
- SX1278 LoRa transceiver operating at 433 MHz.

## Repository Contents

The repository includes:

- **Node firmware:** ESP32-S3 application source code.
- **Sensor interfaces:** Drivers and routines for the connected sensors.
- **LoRa communication:** Node-side transmission and packet-handling routines.
- **Fall detection:** Finite State Machine (FSM) implementation in `src/main.cpp`.
- **PlatformIO configuration:** Project environment and library dependencies.

**Gateway availability:** The gateway firmware used during the experimental campaign is not included as a separate, buildable project in this repository. Consequently, this repository provides the node-side implementation but does not provide all the software required to reproduce the complete communication system independently.

## Fall Detection Logic

The embedded FSM uses a sequence of inertial conditions to identify a potential fall:

1. Free-fall candidate: resultant acceleration below 0.70 g.
2. Impact detection: resultant acceleration above 2.50 g within a 2 s window.
3. Stillness confirmation: acceleration between 0.60 and 1.40 g and angular speed below 30 deg/s for 2 s.
4. Reset timeout: 12 s.
5. Fall status duration: 30 s.

The node starts in `PRUEBAS` mode. Normal operation requires the `ACCION:RUN` command, provided that the IMU is available.

## Hardware and Software

- Microcontroller: ESP32-S3 N16R8.
- Radio module: SX1278, 433 MHz.
- Development framework: Arduino.
- Build environment: PlatformIO.
- Programming language: C/C++.

The PlatformIO environment is defined in `platformio.ini`. Verify that the selected board configuration matches the hardware used before building or uploading the firmware.

## Build Instructions

### 1. Clone the repository

```bash
git clone https://github.com/Mario8597/smart-helmet-esp32s3-lora.git
cd smart-helmet-esp32s3-lora
```

### 2. Open the project

Open the repository folder in Visual Studio Code with the PlatformIO extension installed.

### 3. Build the firmware

Run the following command from the project directory:

```bash
pio run
```

PlatformIO will resolve the dependencies specified in `platformio.ini` and attempt to compile the firmware.

### 4. Upload the firmware

Connect the ESP32-S3 board and select the appropriate serial port.

```bash
pio run --target upload
```

### 5. Open the serial monitor

```bash
pio device monitor --baud 115200
```

## Experimental Data and Reproducibility

The repository provides access to the node firmware and its embedded fall-detection logic. However, some experimental records and system components are not included, including the original radio transmission logs, gateway firmware project, individual ToF measurement trials and complete battery discharge traces.

Therefore, the published source code supports inspection of the node implementation, but does not by itself enable full reproduction of every experimental result.

## Repository

https://github.com/Mario8597/smart-helmet-esp32s3-lora
