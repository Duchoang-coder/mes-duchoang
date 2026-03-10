"""
MES Messenger - A pygame-based messenger application

A complete messaging solution with GUI-based server and CLI clients.
"""

__version__ = "1.0.0"
__author__ = "Du Choang"

from .server.server import MessengerServer
from .client.client import MessengerClient

__all__ = [
    "MessengerServer",
    "MessengerClient",
]
