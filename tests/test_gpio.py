import pytest


class TestGPIO:
    """
    Validation tests for GPIO pins.
    Verifies that digital input/output pins work correctly.
    """

    def test_gpio_set_high(self, device):
        """TC-GPIO-001: A pin set to HIGH must return 1"""
        device.set_gpio(pin=2, state=1)
        result = device.read_gpio(pin=2)
        assert result == 1, f"Expected HIGH (1), received {result}"

    def test_gpio_set_low(self, device):
        """TC-GPIO-002: A pin set to LOW must return 0"""
        device.set_gpio(pin=2, state=0)
        result = device.read_gpio(pin=2)
        assert result == 0, f"Expected LOW (0), received {result}"

    def test_gpio_multiple_pins_independent(self, device):
        """TC-GPIO-003: Two pins must be independent from each other"""
        device.set_gpio(pin=2, state=1)
        device.set_gpio(pin=4, state=0)

        assert device.read_gpio(pin=2) == 1, "Pin 2 should be HIGH"
        assert device.read_gpio(pin=4) == 0, "Pin 4 should be LOW"

    def test_gpio_toggle_stability(self, device, config):
        """TC-GPIO-004: N consecutive toggles must all succeed (N from config)"""
        iterations = config["stability_iterations"]
        errors = 0

        for i in range(iterations):
            expected = i % 2  # Alternates 0, 1, 0, 1...
            device.set_gpio(pin=2, state=expected)
            actual = device.read_gpio(pin=2)

            if actual != expected:
                errors += 1

        assert errors == 0, f"{errors}/{iterations} toggles failed"

    def test_gpio_invalid_state_raises_error(self, device):
        """TC-GPIO-005: An invalid state value must raise a ValueError"""
        with pytest.raises(ValueError):
            device.set_gpio(pin=2, state=5)  # 5 is not a valid state