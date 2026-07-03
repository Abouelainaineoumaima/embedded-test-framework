class TestUART:
    """
    Validation tests for UART communication.
    Verifies that serial communication works correctly.
    """

    def test_uart_send_and_receive(self, device):
        """TC-UART-001: Send a message and verify the ACK response"""
        device.uart_send("HELLO")
        response = device.uart_receive()
        assert response == "ACK:HELLO", f"Unexpected response: {response}"

    def test_uart_empty_buffer(self, device):
        """TC-UART-002: Empty buffer must return an empty string"""
        # First clear the buffer
        device.uart_receive()
        result = device.uart_receive()
        assert result == "", f"Expected empty string, received: '{result}'"

    def test_uart_multiple_messages_in_order(self, device):
        """TC-UART-003: Multiple messages must be received in the correct order"""
        messages = ["MSG1", "MSG2", "MSG3"]

        for msg in messages:
            device.uart_send(msg)

        for msg in messages:
            response = device.uart_receive()
            assert response == f"ACK:{msg}", \
                f"Expected ACK:{msg}, received: {response}"

    def test_uart_large_message(self, device):
        """TC-UART-004: A large message must be handled correctly"""
        large_message = "A" * 256
        device.uart_send(large_message)
        response = device.uart_receive()
        assert response == f"ACK:{large_message}", \
            "Large message was not handled correctly"

    def test_uart_special_characters(self, device):
        """TC-UART-005: Special characters must be transmitted correctly"""
        special_message = "HELLO@#$%123"
        device.uart_send(special_message)
        response = device.uart_receive()
        assert response == f"ACK:{special_message}", \
            f"Special characters not handled correctly: {response}"