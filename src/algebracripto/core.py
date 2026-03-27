from .models import Point, WalletData, Network
from .crypto import WalletKeys

from .shapes.line import LineGenerator
from .shapes.circle import CircleGenerator
from .shapes.parabola import ParabolaGenerator
from .shapes.intersection import IntersectionGenerator
from .shapes.wave import WaveGenerator

class AlgebraCrypto:
    """
    Main orchestrator for generating and recovering deterministic cryptographic wallets 
    using geometric curves and equations.
    """
    
    def __init__(self, entropy_limit: int = 10**6):
        """
        Args:
            entropy_limit: Upper bound limit for random parameter generation.
        """
        self._limit = entropy_limit

    def create_line_wallet(self, origin: Point, network: Network = Network.EVM, password: str = "") -> WalletData:
        """Generates a wallet using a linear equation passing through the origin."""
        return LineGenerator.create(origin, self._limit, network, password=password)

    def recover_line_wallet(self, origin: Point, recovery_point: Point, network: Network = Network.EVM, password: str = "") -> WalletKeys:
        """Recovers an existing line wallet using its mental origin and recovery point."""
        return LineGenerator.recover(origin, recovery_point, network, password=password)

    def create_circle_wallet(self, center: Point, network: Network = Network.EVM, password: str = "") -> WalletData:
        """Generates a wallet starting from a mental circle center."""
        return CircleGenerator.create(center, network, password=password)

    def recover_circle_wallet(self, center: Point, recovery_point: Point, network: Network = Network.EVM, password: str = "") -> WalletKeys:
        """Recovers an existing circle wallet from the center and radius endpoint."""
        return CircleGenerator.recover(center, recovery_point, network, password=password)

    def create_parabola_wallet(self, vertex: Point, network: Network = Network.EVM, password: str = "") -> WalletData:
        """Generates a wallet bounded by a simulated parabola curve."""
        return ParabolaGenerator.create(vertex, self._limit, network, password=password)

    def recover_parabola_wallet(self, vertex: Point, recovery_point: Point, network: Network = Network.EVM, password: str = "") -> WalletKeys:
        """Recovers a parabola wallet using its vertex and generated coordinates."""
        return ParabolaGenerator.recover(vertex, recovery_point, network, password=password)

    def create_intersection_wallet(self, m1: int, m2: int, network: Network = Network.EVM, password: str = "") -> WalletData:
        """Generates a wallet using the intersection limits of two linear slopes."""
        return IntersectionGenerator.create(m1, m2, self._limit, network, password=password)

    def recover_intersection_wallet(self, m1: int, m2: int, intercept_1: int, intercept_2: int, network: Network = Network.EVM, password: str = "") -> WalletKeys:
        """Recovers an intersection wallet by solving the lines linear system."""
        return IntersectionGenerator.recover(m1, m2, intercept_1, intercept_2, network, password=password)

    def create_wave_wallet(self, amplitude: int, network: Network = Network.EVM, target_peak: int = 7, password: str = "") -> WalletData:
        """Generates a wallet derived from simulated wave frequencies and target peaks."""
        return WaveGenerator.create(amplitude, self._limit, network, target_peak, password=password)

    def recover_wave_wallet(self, amplitude: int, peak_x_coordinate: int, network: Network = Network.EVM, target_peak: int = 7, password: str = "") -> WalletKeys:
        """Recovers a wave wallet resolving the frequency against an exact coordinate integer."""
        return WaveGenerator.recover(amplitude, peak_x_coordinate, network, target_peak, password=password)