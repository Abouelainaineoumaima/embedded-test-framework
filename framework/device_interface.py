from pathlib import Path

import yaml

from framework.logger import get_logger
from framework.mock_device import MockDevice

log = get_logger("device_interface")

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_CONFIG = PROJECT_ROOT / "config" / "config.yaml"


def load_config(config_path=DEFAULT_CONFIG) -> dict:
    with open(config_path, "r", encoding="utf-8") as f:
        return yaml.safe_load(f)


class DeviceInterface:
    """
    Unified interface for interacting with the target device.
    Automatically selects either the mock device or the real hardware
    based on the configuration file.
    """

    def __init__(self, config_path=DEFAULT_CONFIG):
        self.config = load_config(config_path)["device"]

        if self.config["use_mock"]:
            log.info("Mode: MOCK (hardware simulation)")
            self.device = MockDevice()
        else:
            # Real hardware support (pyserial) is on the roadmap.
            raise NotImplementedError(
                "Real hardware mode is not implemented yet. "
                "Set 'use_mock: true' in config/config.yaml."
            )

    def connect(self):
        self.device.connect()

    def disconnect(self):
        self.device.disconnect()

    def set_gpio(self, pin, state):
        return self.device.set_gpio(pin, state)

    def read_gpio(self, pin):
        return self.device.read_gpio(pin)

    def uart_send(self, message):
        return self.device.uart_send(message)

    def uart_receive(self):
        return self.device.uart_receive()

    def uart_flush(self):
        return self.device.uart_flush()

    def read_adc(self, channel):
        return self.device.read_adc(channel)

    def inject_fault(self, fault_type):
        return self.device.inject_fault(fault_type)
