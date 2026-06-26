"""
event_monitor.py
Safe Keystroke Event Monitor

Monitors keyboard events ONLY inside
the Keystroke Visualizer application.
"""

from database import save_keystroke
from utils import (
    format_event,
    log_info,
    log_exception
)

from settings import SPECIAL_KEYS


class EventMonitor:

    def __init__(
        self,
        output_callback=None,
        counter_callback=None
    ):

        self.output_callback = output_callback
        self.counter_callback = counter_callback

        self.total_keys = 0

    def normalize_key(self, key_name):

        if key_name in SPECIAL_KEYS:
            return SPECIAL_KEYS[key_name]

        return key_name.upper()

    def handle_keypress(self, event):

        try:

            key_name = self.normalize_key(
                event.keysym
            )

            save_keystroke(key_name)

            self.total_keys += 1

            message = format_event(
                key_name
            )

            log_info(message)

            if self.output_callback:

                self.output_callback(
                    message
                )

            if self.counter_callback:

                self.counter_callback(
                    self.total_keys
                )

        except Exception as error:

            log_exception(error)

    def reset_counter(self):

        self.total_keys = 0

    def get_total_keys(self):

        return self.total_keys