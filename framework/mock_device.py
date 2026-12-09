import random
import time

from framework.logger import get_logger

log = get_logger("mock_device")

NOMINAL_TEMPERATURE = 25.0
SPIKE_TEMPERATURE = 999.0


class MockDevice:
    """
    Simulates an ESP32 device for testing without real hardware.
    """

    def __init__(self):
        self._gpio_states = {}
        self._uart_buffer = []
        self._base_temperature = NOMINAL_TEMPERATURE
        self._frozen_value = None
        self.connected = False

    # ── Connection ─────────────────────────────────────────

    def connect(self):
        time.sleep(0.1)
        self.connected = True
        log.info("Device connected (mock)")

    def disconnect(self):
        self.connected = False
        log.info("Device disconnected (mock)")

    def is_connected(self):
        return self.connected

    # ── GPIO Interface ─────────────────────────────────────

    def set_gpio(self, pin: int, state: int):
        if state not in (0, 1):
            raise ValueError(f"State must be 0 or 1, received: {state}")
        self._gpio_states[pin] = state

    def read_gpio(self, pin: int) -> int:
        return self._gpio_states.get(pin, 0)

    # ── UART Communication ─────────────────────────────────

    def uart_send(self, message: str):
        # The simulated firmware answers every message with "ACK:<message>"
        self._uart_buffer.append(f"ACK:{message}")

    def uart_receive(self) -> str:
        if self._uart_buffer:
            return self._uart_buffer.pop(0)
        return ""

    def uart_flush(self):
        """Discard every message waiting in the receive buffer."""
        self._uart_buffer.clear()

    # ── ADC / Temperature Sensor ───────────────────────────

    def read_adc(self, channel: int) -> float:
        # A frozen sensor keeps returning exactly the same value
        if self._frozen_value is not None:
            return self._frozen_value

        # Add a small random noise to simulate a real sensor
        noise = random.uniform(-0.5, 0.5)
        return round(self._base_temperature + noise, 2)

    # ── Fault Injection ────────────────────────────────────

    def inject_fault(self, fault_type: str):
        """
        Inject different fault scenarios for validation testing.
        """
        if fault_type == "temperature_spike":
            self._base_temperature = SPIKE_TEMPERATURE

        elif fault_type == "temperature_freeze":
            self._frozen_value = round(self._base_temperature, 2)

        elif fault_type == "reset":
            self._base_temperature = NOMINAL_TEMPERATURE
            self._frozen_value = None

        else:
            raise ValueError(f"Unknown fault type: {fault_type}")

        log.info("Fault injected: %s", fault_type)
