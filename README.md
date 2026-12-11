# Smart Helmet for Underground Mining

Source code and analysis files for the manuscript *Design and Experimental Validation of a Smart Helmet with LoRa Telemetry and Finite State Machine-Based Fall Detection for Underground Mining*.

The prototype uses an ESP32-S3, an SX1278 LoRa transceiver (433 MHz) and MPU6050, BMP280, AHT20, VL53L0X and MQ-7 sensors. It reports telemetry and a fall flag to a gateway.

This is a research prototype. It has not been assessed for use in potentially explosive atmospheres and must not be deployed in classified hazardous areas.

## Repository layout

```
.
├── platformio.ini        Node build configuration
├── src/, include/        Node firmware (ESP32-S3)
├── gateway/              Gateway (receiver) firmware, separate PlatformIO project
└── analysis/
    ├── EvaluarCaidas.py  Offline fall-detection evaluation
    ├── requirements.txt  Python dependencies
    ├── data/datos_maestro_200_ensayos.csv       200 labelled trials, 100 000 IMU samples
    └── results/resultados_por_ensayo.csv        Per-trial detector outputs
```

## Version used in the manuscript

Use the tagged release, not the latest commit:

```bash
git clone https://github.com/Mario8597/smart-helmet-esp32s3-lora.git
cd smart-helmet-esp32s3-lora
git checkout v1.0-ijeee
```

## Build the node firmware

Requirements:

- PlatformIO Core: 6.2.0
- Platform `espressif32`: 6.12.0
- Libraries, resolved by PlatformIO from `lib_deps`: LoRa 0.8.0, VL53L0X 1.3.1

From the repository root:

```bash
pio run
pio run --target upload
pio device monitor --baud 115200
```

The environment targets the board `4d_systems_esp32s3_gen4_r8n16`. Check that it matches your module, and set the serial port with `--upload-port` if PlatformIO does not detect it.

At start-up the node is in `PRUEBAS` mode; normal operation requires the `ACCION:RUN` command and an available IMU.

## Build the gateway

```bash
cd gateway
pio run
pio run --target upload
```

The gateway project targets a generic `esp32dev` board (SPI pins: SCK 18, MISO 19, MOSI 23, SS 5, RST 14, DIO0 26). It sets only the carrier frequency (433 MHz) and enables the CRC. Spreading factor, bandwidth, coding rate, preamble and sync word are not set in the source, and arduino-LoRa 0.8.0 does not set them in `begin()`; the radio therefore keeps its reset values. It prints each packet with RSSI and SNR on the serial port at 115200 baud.

## Fall detection

The embedded state machine is in `src/main.cpp`. Its thresholds are:

| Stage | Condition |
|---|---|
| Candidate | resultant acceleration below 0.70 g |
| Impact | above 2.50 g within 2 s of the candidate |
| Stillness | 0.60 to 1.40 g and angular speed below 30 deg/s for 2 s |
| Timeout | 12 s |
| Fall flag | active for 30 s |

The offline evaluator in `analysis/` is a separate implementation with its own thresholds. Its results do not describe the embedded detector running in real time.

## Offline analysis

```bash
cd analysis
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python EvaluarCaidas.py
```

The script prints the confusion counts of the simple threshold detector and of the FSM detector. It was run with Python 3.12.3. `results/resultados_por_ensayo.csv` lists the per-trial output of both detectors.

## Not included

Original radio logs, individual ToF trials and complete battery discharge traces are not part of this repository, so the communication results cannot be fully reproduced from it.
