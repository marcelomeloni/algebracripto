from enum import Enum
from dataclasses import dataclass
from typing import Dict, Any

class CurveTypes(Enum):
    """Enumeration of supported geometric curve types for entropy generation."""
    LINE = "line"
    CIRCLE = "circle"
    PARABOLA = "parabola"
    INTERSECTION = "intersection"
    WAVE = "wave"

class Network(Enum):
    """Supported blockchain networks for wallet generation."""
    EVM = "evm"
    SOLANA = "solana"

@dataclass(frozen=True)
class Point:
    """Represents a 2D mathematical point used as coordinate limits."""
    x: int
    y: int

@dataclass(frozen=True)
class WalletKeys:
    """Stores the generated public and private keys, along with network context."""
    private_key: str
    public_key: str
    network: str

@dataclass(frozen=True)
class WalletData:
    """Aggregates geometric recovery data and the generated WalletKeys."""
    recovery_data: Dict[str, Any]
    keys: WalletKeys