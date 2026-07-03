import random
import time


class MockDevice:
    """
    Simulates an ESP32 device for testing without real hardware.
    """

    def __init__(self):
        self._gpio_states = {}
        self._uart_buffer = []
        self._base_temperature = 25.0
        self.connected = False

    # ── Connection ─────────────────────────────────────────

    def connect(self):
        time.sleep(0.1)
        self.connected = True
        print("[MOCK] Device connected")

    def disconnect(self):
        self.connected = False
        print("[MOCK] Device disconnected")

    def is_connected(self):
        return self.connected

    # ── GPIO Interface ─────────────────────────────────────

    def set_gpio(self, pin: int, state: int):
        if state not in [0, 1]:
            raise ValueError(f"State must be 0 or 1, received: {state}")
        self._gpio_states[pin] = state

    def read_gpio(self, pin: int) -> int:
        return self._gpio_states.get(pin, 0)

    # ── UART Communication ─────────────────────────────────

    def uart_send(self, message: str):
        response = f"ACK:{message}"
        self._uart_buffer.append(response)

    def uart_receive(self) -> str:
        if self._uart_buffer:
            return self._uart_buffer.pop(0)
        return ""

    # ── ADC / Temperature Sensor ───────────────────────────

    def read_adc(self, channel: int) -> float:
        if self._base_temperature is None:
            return None

        # Add a small random noise to simulate a real sensor
        noise = random.uniform(-0.5, 0.5)
        return round(self._base_temperature + noise, 2)

    # ── Fault Injection ────────────────────────────────────

    def inject_fault(self, fault_type: str):
        """
        Inject different fault scenarios for validation testing.
        """
        if fault_type == "temperature_spike":
            self._base_temperature = 999.0

        elif fault_type == "temperature_freeze":
            self._base_temperature = None

        elif fault_type == "reset":
            self._base_temperature = 25.0