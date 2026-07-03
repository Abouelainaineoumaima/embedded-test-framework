import yaml
from framework.mock_device import MockDevice


class DeviceInterface:
    """
    Unified interface for interacting with the target device.
    Automatically selects either the mock device or the real hardware
    based on the configuration file.
    """

    def __init__(self, config_path="config/config.yaml"):
        with open(config_path, "r") as f:
            config = yaml.safe_load(f)

        self.config = config["device"]

        if self.config["use_mock"]:
            print("Mode: MOCK (hardware simulation)")
            self.device = MockDevice()
        else:
            print(f"Mode: REAL HARDWARE on port {self.config['port']}")
            # The real hardware implementation will be added later.
            self.device = MockDevice()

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

    def read_adc(self, channel):
        return self.device.read_adc(channel)

    def inject_fault(self, fault_type):
        return self.device.inject_fault(fault_type)