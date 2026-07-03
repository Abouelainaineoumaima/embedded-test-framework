import pytest
from framework.device_interface import DeviceInterface


@pytest.fixture(scope="session")
def device():
    """
    Shared fixture for all test sessions.
    Creates the device connection once and closes it after all tests are done.
    """
    print("\n[SETUP] Connecting to device...")
    dev = DeviceInterface(config_path="config/config.yaml")
    dev.connect()

    yield dev  # All tests run here

    print("\n[TEARDOWN] Disconnecting from device...")
    dev.disconnect()