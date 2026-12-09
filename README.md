# Embedded Device Test Framework

[![tests](https://github.com/abouelainaineoumaima/embedded-test-framework/actions/workflows/tests.yml/badge.svg)](https://github.com/abouelainaineoumaima/embedded-test-framework/actions/workflows/tests.yml)

A test automation framework for validating embedded devices (ESP32, Raspberry Pi), built with **Python** and **pytest**.
It runs **without any hardware** thanks to a simulated device (mock), so the whole test suite can run on any PC and in CI.

## Why this project

In embedded validation, tests are often blocked because the hardware is not available yet.
This framework separates the **tests** from the **device**: tests talk to a single `DeviceInterface`,
and the configuration decides whether that interface drives a simulated device or (later) a real board.

## Features

- ✅ **GPIO** validation: set, read, pin independence, toggle stability, invalid input handling
- ✅ **UART** communication: send/receive, empty buffer, message order, large messages, special characters
- ✅ **ADC** temperature sensor: valid range, data type, precision, noise
- ✅ **Fault injection**: temperature spike, frozen sensor, reset/recovery
- ✅ **Independent tests**: device state is reset before and after every test
- ✅ **Configurable** thresholds and iterations (`config/config.yaml`)
- ✅ **Logging** to the console and to `logs/test_execution.log`
- ✅ **HTML test report** generated on every run
- ✅ **Continuous Integration** with GitHub Actions on every push

## Architecture

```
            ┌──────────────────────────┐
            │      pytest test suite   │
            │  test_gpio / uart / adc  │
            └────────────┬─────────────┘
                         │
            ┌────────────▼─────────────┐
            │     DeviceInterface      │◄── config/config.yaml
            └────────────┬─────────────┘
                         │ use_mock: true
            ┌────────────▼─────────────┐
            │  MockDevice (ESP32 sim)  │   Real hardware (pyserial): roadmap
            └──────────────────────────┘
```

## Project structure

```
embedded-test-framework/
├── .github/workflows/tests.yml  # CI: runs the tests on every push
├── config/
│   └── config.yaml              # Device and test parameters
├── framework/
│   ├── device_interface.py      # Single entry point to interact with the device
│   ├── mock_device.py           # Simulated ESP32 (no hardware required)
│   └── logger.py                # Logging to console and file
├── tests/
│   ├── conftest.py              # Shared pytest fixtures (device, config, state reset)
│   ├── test_gpio.py             # GPIO validation tests
│   ├── test_uart.py             # UART communication tests
│   └── test_adc.py              # ADC / temperature sensor tests
├── reports/                     # Generated HTML test reports
├── logs/                        # Generated execution logs
├── pytest.ini                   # pytest options (HTML report)
└── requirements.txt
```

## Getting started

**1. Clone the repository**

```bash
git clone https://github.com/abouelainaineoumaima/embedded-test-framework.git
cd embedded-test-framework
```

**2. Create and activate a virtual environment**

```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Linux / macOS
source venv/bin/activate
```

**3. Install the dependencies**

```bash
pip install -r requirements.txt
```

**4. Run the tests**

```bash
pytest
```

The HTML report is written to `reports/test_report.html`.

## Configuration

`config/config.yaml`:

```yaml
device:
  port: "/dev/ttyUSB0"   # COM3 on Windows
  baudrate: 115200
  timeout: 2
  use_mock: true          # true = simulation | false = real hardware (roadmap)

test:
  stability_iterations: 100
  temperature_min: -10.0
  temperature_max: 85.0
```

## Test cases

| ID | Area | What is verified |
|----|------|------------------|
| TC-GPIO-001 | GPIO | A pin set HIGH reads 1 |
| TC-GPIO-002 | GPIO | A pin set LOW reads 0 |
| TC-GPIO-003 | GPIO | Two pins are independent |
| TC-GPIO-004 | GPIO | N consecutive toggles all succeed |
| TC-GPIO-005 | GPIO | An invalid state raises `ValueError` |
| TC-UART-001 | UART | A sent message is acknowledged (`ACK:<msg>`) |
| TC-UART-002 | UART | An empty buffer returns an empty string |
| TC-UART-003 | UART | Messages are received in order |
| TC-UART-004 | UART | A 256-byte message is handled |
| TC-UART-005 | UART | Special characters are transmitted unchanged |
| TC-ADC-001 | ADC | Temperature is within the configured range |
| TC-ADC-002 | ADC | The value is a float |
| TC-ADC-003 | ADC | Readings are not frozen (noise present) |
| TC-ADC-004 | ADC | At most 2 decimal places |
| TC-ADC-005 | Fault injection | A temperature spike is detected as out of range |
| TC-ADC-006 | Fault injection | A frozen sensor is detected |
| TC-ADC-007 | Fault injection | The sensor recovers after reset |

## Test results

```
17 passed
```

## Roadmap

- [ ] Real hardware driver over UART with `pyserial` (ESP32 firmware command protocol)
- [ ] MQTT tests for IoT devices (publish/subscribe, payload validation, broker loss)
- [ ] Raspberry Pi target

## Author

**Oumaima Abouelainaine** — Embedded Test & Validation Engineer
