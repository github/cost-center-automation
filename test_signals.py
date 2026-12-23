"""Regression tests for CLI startup on platforms with different signals."""

import signal
import unittest
from unittest.mock import Mock, call, ANY, patch

import main


class SignalHandlerTests(unittest.TestCase):
    def test_interrupt_without_sigpipe(self):
        signals = Mock(spec=["signal", "SIGINT"], SIGINT=signal.SIGINT)
        with patch.object(main, "signal", signals):
            main.setup_signal_handlers()
        signals.signal.assert_called_once_with(signal.SIGINT, ANY)

    def test_broken_pipe_and_interrupt(self):
        signals = Mock(SIGPIPE=13, SIGINT=signal.SIGINT)
        with patch.object(main, "signal", signals):
            main.setup_signal_handlers()
        signals.signal.assert_has_calls(
            [call(signals.SIGPIPE, ANY), call(signal.SIGINT, ANY)], any_order=True
        )
