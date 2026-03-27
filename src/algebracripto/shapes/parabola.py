import secrets
from ..models import Point, WalletData, CurveTypes, Network
from ..crypto import CryptoEngine, WalletKeys
from ..exceptions import InvalidPointError

class ParabolaGenerator:
    """Mathematical generator for deterministic wallets based on quadratic functions."""
    @staticmethod
    def create(vertex: Point, limit: int, network: Network, password: str = "") -> WalletData:
        """Creates a wallet using a random parabola passing through the mental vertex."""
        a = secrets.randbelow(limit) + 1
        dx = secrets.randbelow(1000) + 1 
        
        recovery_pt = Point(vertex.x + dx, vertex.y + a * (dx**2))
        seed = CryptoEngine.derive_seed(CurveTypes.PARABOLA.value, a, vertex.x, vertex.y, password=password)
        
        return WalletData(
            recovery_data={"recovery_point": recovery_pt},
            keys=CryptoEngine.generate_keypair(seed, network)
        )

    @staticmethod
    def recover(vertex: Point, recovery_point: Point, network: Network, password: str = "") -> WalletKeys:
        """Recovers a wallet from the mental vertex and the recovery geometric point."""
        dx = recovery_point.x - vertex.x
        dy = recovery_point.y - vertex.y
        
        if dx == 0 or dy % (dx**2) != 0:
            raise InvalidPointError("Point does not form a valid integer parabolic coefficient.")
            
        a = dy // (dx**2)
        seed = CryptoEngine.derive_seed(CurveTypes.PARABOLA.value, a, vertex.x, vertex.y, password=password)
        return CryptoEngine.generate_keypair(seed, network)