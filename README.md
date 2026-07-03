Embedded Device Test Framework

A professional test automation framework for validating embedded devices (ESP32, Raspberry Pi).
Built with Python and pytest, designed to run with or without real hardware using a mock device simulator.

Project Structure
embedded-test-framework/
├── config/
│   └── config.yaml          # Device configuration (port, baudrate, mock mode)
├── framework/
│   ├── device_interface.py  # Single entry point to interact with the device
│   ├── mock_device.py       # Simulated ESP32 device (no hardware required)
│   ├── logger.py            # Structured logging
│   └── reporter.py          # HTML report generation
├── tests/
│   ├── conftest.py          # Shared pytest fixtures
│   ├── test_gpio.py         # GPIO validation tests
│   ├── test_uart.py         # UART communication tests
│   └── test_adc.py          # ADC / temperature sensor tests
├── reports/                 # Auto-generated HTML test reports
└── logs/                    # Execution logs


Features


✅ GPIO validation tests (set, read, toggle stability)
✅ UART communication tests (send, receive, special characters)
✅ ADC sensor tests (range, precision, fault injection)
✅ Fault Injection Testing (temperature spike, sensor freeze, reset)
✅ Mock device simulator (no hardware needed)
✅ Auto-generated HTML test report
✅ Clean and scalable framework architecture

Technologies

Tool                                Purpose
¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨¨
Python 3.14                         Main language                       
pytest                              Test execution engine
pytest-html                         HTML report generation
PyYAML                              Configuration management
pyserial                            Serial communication (real hardware)¨

Getting Started

1. Clone the repository
git clone https://github.com/abouelainaineoumaima/embedded-test-framework.git
cd embedded-test-framework

2. Create and activate virtual environment
python -m venv venv

# Windows
venv\Scripts\activate

# Linux / Mac
source venv/bin/activate

3. Install dependencies

bashpip install -r requirements.txt

4. Run the tests

bashpytest tests/ -v --html=reports/test_report.html --self-contained-html

Configuration

Edit config/config.yaml to switch between mock and real hardware :

yamldevice:
  port: "/dev/ttyUSB0"   # COM3 on Windows
  baudrate: 115200
  timeout: 2
  use_mock: true          # true = simulation | false = real hardware

test:
  stability_iterations: 100
  temperature_min: -10.0
  temperature_max: 85.0

Test Results

16 passed in 0.34s

tests/test_adc.py::TestADC::test_temperature_in_valid_range     PASSED
tests/test_adc.py::TestADC::test_temperature_is_float           PASSED
tests/test_adc.py::TestADC::test_temperature_not_constant       PASSED
tests/test_adc.py::TestADC::test_temperature_precision          PASSED
tests/test_adc.py::TestADC::test_fault_injection_spike          PASSED
tests/test_adc.py::TestADC::test_fault_injection_reset          PASSED
tests/test_gpio.py::TestGPIO::test_gpio_set_high                PASSED
tests/test_gpio.py::TestGPIO::test_gpio_set_low                 PASSED
tests/test_gpio.py::TestGPIO::test_gpio_multiple_pins_indep     PASSED
tests/test_gpio.py::TestGPIO::test_gpio_toggle_stability        PASSED
tests/test_gpio.py::TestGPIO::test_gpio_invalid_state_raises    PASSED
tests/test_uart.py::TestUART::test_uart_send_and_receive        PASSED
tests/test_uart.py::TestUART::test_uart_empty_buffer            PASSED
tests/test_uart.py::TestUART::test_uart_multiple_messages       PASSED
tests/test_uart.py::TestUART::test_uart_large_message           PASSED
tests/test_uart.py::TestUART::test_uart_special_characters      PASSED


Author

Oumaima ABOUEL-AINAINE
Embedded Test & Validation Engineer