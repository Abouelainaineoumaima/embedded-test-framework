class TestADC:
    """
    Validation tests for the ADC (Analog to Digital Converter).
    Simulates a temperature sensor connected to the ESP32.
    """

    TEMP_MIN = -10.0
    TEMP_MAX = 85.0

    def test_temperature_in_valid_range(self, device):
        """TC-ADC-001: Temperature must be within the valid range [-10°C, 85°C]"""
        temp = device.read_adc(channel=0)
        assert self.TEMP_MIN <= temp <= self.TEMP_MAX, \
            f"Temperature out of range: {temp}°C"

    def test_temperature_is_float(self, device):
        """TC-ADC-002: The returned value must be a float"""
        temp = device.read_adc(channel=0)
        assert isinstance(temp, float), \
            f"Expected float, received: {type(temp)}"

    def test_temperature_not_constant(self, device):
        """TC-ADC-003: 10 consecutive readings must not all be identical"""
        readings = [device.read_adc(channel=0) for _ in range(10)]
        unique_values = set(readings)
        assert len(unique_values) > 1, \
            "Sensor appears to be frozen on a single value"

    def test_temperature_precision(self, device):
        """TC-ADC-004: Temperature value must have at most 2 decimal places"""
        temp = device.read_adc(channel=0)
        decimal_places = len(str(temp).split(".")[-1])
        assert decimal_places <= 2, \
            f"Too many decimal places: {temp}"

    def test_fault_injection_spike(self, device):
        """TC-ADC-005: A temperature spike fault must produce an out-of-range value"""
        device.inject_fault("temperature_spike")
        temp = device.read_adc(channel=0)

        is_out_of_range = temp < self.TEMP_MIN or temp > self.TEMP_MAX
        assert is_out_of_range, \
            "Injected fault was not detected"

        # Reset device back to normal after test
        device.inject_fault("reset")

    def test_fault_injection_reset(self, device):
        """TC-ADC-006: After reset, temperature must be back in valid range"""
        device.inject_fault("temperature_spike")
        device.inject_fault("reset")

        temp = device.read_adc(channel=0)
        assert self.TEMP_MIN <= temp <= self.TEMP_MAX, \
            f"Temperature not restored after reset: {temp}°C"