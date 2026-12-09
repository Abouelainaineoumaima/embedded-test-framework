class TestADC:
    """
    Validation tests for the ADC (Analog to Digital Converter).
    Simulates a temperature sensor connected to the ESP32.
    """

    def test_temperature_in_valid_range(self, device, config):
        """TC-ADC-001: Temperature must be within the valid range from the config"""
        temp = device.read_adc(channel=0)
        assert config["temperature_min"] <= temp <= config["temperature_max"], \
            f"Temperature out of range: {temp}°C"

    def test_temperature_is_float(self, device):
        """TC-ADC-002: The returned value must be a float"""
        temp = device.read_adc(channel=0)
        assert isinstance(temp, float), \
            f"Expected float, received: {type(temp)}"

    def test_temperature_not_constant(self, device):
        """TC-ADC-003: 10 consecutive readings must not all be identical"""
        readings = [device.read_adc(channel=0) for _ in range(10)]
        assert len(set(readings)) > 1, \
            "Sensor appears to be frozen on a single value"

    def test_temperature_precision(self, device):
        """TC-ADC-004: Temperature value must have at most 2 decimal places"""
        temp = device.read_adc(channel=0)
        assert round(temp, 2) == temp, \
            f"Too many decimal places: {temp}"

    def test_fault_injection_spike(self, device, config):
        """TC-ADC-005: A temperature spike fault must produce an out-of-range value"""
        device.inject_fault("temperature_spike")
        temp = device.read_adc(channel=0)

        is_out_of_range = (temp < config["temperature_min"]
                           or temp > config["temperature_max"])
        assert is_out_of_range, "Injected spike was not detected"

    def test_fault_injection_freeze(self, device):
        """TC-ADC-006: A frozen sensor must be detectable (identical readings)"""
        device.inject_fault("temperature_freeze")
        readings = [device.read_adc(channel=0) for _ in range(10)]
        assert len(set(readings)) == 1, \
            "Injected freeze was not detected: readings still vary"

    def test_fault_injection_reset(self, device, config):
        """TC-ADC-007: After reset, temperature must be back in valid range"""
        device.inject_fault("temperature_spike")
        device.inject_fault("reset")

        temp = device.read_adc(channel=0)
        assert config["temperature_min"] <= temp <= config["temperature_max"], \
            f"Temperature not restored after reset: {temp}°C"
