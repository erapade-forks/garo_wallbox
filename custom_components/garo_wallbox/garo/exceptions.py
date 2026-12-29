class NotSupportedError(Exception):
    """The wallbox has no such endpoint."""


class NoReadingError(Exception):
    """The wallbox answered, but had no usable reading for the meter."""
