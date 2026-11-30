"""Named values for notification options.

Both are ``IntEnum``s, so they serialise to the plain integers the TV app
expects and plain ints keep working: ``position=0`` and
``position=Position.TOP_RIGHT`` send the same payload.
"""

from enum import IntEnum


class Position(IntEnum):
    """Where on the screen the notification appears."""

    TOP_RIGHT = 0
    TOP_LEFT = 1
    BOTTOM_RIGHT = 2
    BOTTOM_LEFT = 3


class Priority(IntEnum):
    """Notification priority."""

    LOW = 0
    DEFAULT = 1
    HIGH = 2
