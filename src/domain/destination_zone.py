"""Destination zone"""

from enum import Enum, auto


class DestinationZone(Enum):
    """Destination's zone"""

    LOCAL = auto()
    REGIONAL = auto()
    NATIONAL = auto()
    REMOTE = auto()
