# Smart Helmet with LoRa Telemetry and Fall Detection

This repository contains the firmware and evaluation resources associated with the research article:

**Design and Experimental Validation of a Smart Helmet with LoRa Telemetry and Finite State Machine-Based Fall Detection for Underground Mining**

## Repository Structure

```text
smart-helmet-esp32s3-lora/
├── README.md
├── platformio.ini
├── include/
├── src/
├── gateway/
│   ├── platformio.ini
│   └── src/
│       └── main.cpp
└── analysis/
    ├── EvaluarCaidas.py
    ├── data/
    │   └── datos_maestro_200_ensayos.csv
    └── results/
        └── resultados_por_ensayo.csv
```

## Hardware

The smart helmet prototype is based on an ESP32-S3 N16R8 microcontroller and an SX1278 LoRa transceiver operating at 433 MHz.

The sensing subsystem includes:

- MPU6050 inertial measurement unit.
- BMP280 pressure sensor.
- AHT20 temperature and humidity sensor.
- VL53L0X time-of-flight sensor.
- MQ-7 gas sensor.

The gateway uses an ESP32-based receiver with an SX1278 LoRa interface.

## Firmware

### Helmet Node

The main firmware is located in the repository root.

It implements sensor acquisition, LoRa transmission, and an embedded finite state machine (FSM) for fall detection.

The embedded FSM uses the following conditions:

- Fall candidate: acceleration magnitude below 0.70 g.
- Impact detection: acceleration magnitude above 2.50 g within a 2 s window.
- Stillness confirmation: acceleration magnitude between 0.60 g and 1.40 g, with angular velocity below 30 °/s for 2 s.
- Reset timeout: 12 s.
- Fall status duration: 30 s.

The firmware starts in `PRUEBAS` mode. The command `ACCION:RUN` is required to activate normal operation.

### LoRa Gateway

The gateway firmware is provided as an independent PlatformIO project in the `gateway/` directory.

It receives LoRa packets and forwards the decoded information through the serial interface.

## Building the Firmware

Both firmware projects require PlatformIO.

**Helmet node:**

```bash
pio run
```

Run this command from the repository root.

**Gateway:**

```bash
cd gateway
pio run
```

Run this command from the `gateway/` directory.

## Fall Detection Evaluation

The offline evaluation resources are located in `analysis/`.

- `data/datos_maestro_200_ensayos.csv`: labelled dataset used for the evaluation.
- `EvaluarCaidas.py`: Python evaluation script.
- `results/resultados_por_ensayo.csv`: per-trial evaluation results.

The evaluation dataset contains 200 labelled trials, comprising fall and non-fall records.

Python dependencies include:

```bash
pip install numpy pandas
```

Run the evaluation script from the `analysis/` directory:

```bash
python EvaluarCaidas.py
```

## Experimental Scope and Limitations

The reported underground communication measurements were obtained in a mine area previously verified as non-explosive.

The prototype has not been certified for use in potentially explosive atmospheres. Compliance with IEC 60079 requirements and formal electromagnetic compatibility assessment have not been demonstrated.

The offline fall detection results should not be interpreted as real-time performance measurements of the embedded detector.

The repository does not include the original raw LoRa field logs or complete battery discharge records.

## Repository

Source code and evaluation resources:

https://github.com/Mario8597/smart-helmet-esp32s3-lora
