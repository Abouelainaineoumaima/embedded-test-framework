import pytest

from framework.device_interface import DeviceInterface, load_config


@pytest.fixture(scope="session")
def config():
    """Test parameters loaded from config/config.yaml."""
    return load_config()["test"]


@pytest.fixture(scope="session")
def device():
    """
    Shared device connection for the whole test session.
    Connects once before the first test and disconnects after the last one.
    """
    dev = DeviceInterface()
    dev.connect()

    yield dev  # All tests run here

    dev.disconnect()


@pytest.fixture(autouse=True)
def clean_device_state(device):
    """
    Runs around every test so that tests stay independent:
    a failing test can never leave a fault active for the next tests.
    """
    device.inject_fault("reset")
    device.uart_flush()

    yield

    device.inject_fault("reset")
    device.uart_flush()
