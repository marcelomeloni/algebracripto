import secrets
from ..models import Point, WalletData, CurveTypes, Network
from ..crypto import CryptoEngine, WalletKeys
from ..exceptions import InvalidPointError

class LineGenerator:
    """Mathematical generator for deterministic wallets based on linear equations."""
    @staticmethod
    def create(origin: Point, limit: int, network: Network, password: str = "") -> WalletData:
        """Creates a wallet using a random line passing through the mental origin."""
        slope = secrets.randbelow(limit) + 1
        dx = secrets.randbelow(limit) + 1
        
        recovery_pt = Point(origin.x + dx, origin.y + slope * dx)
        seed = CryptoEngine.derive_seed(CurveTypes.LINE.value, slope, origin.x, origin.y, password=password)
        
        return WalletData(
            recovery_data={"recovery_point": recovery_pt},
            keys=CryptoEngine.generate_keypair(seed, network)
        )

    @staticmethod
    def recover(origin: Point, recovery_point: Point, network: Network, password: str = "") -> WalletKeys:
        """Recovers a wallet keys pair using the mental origin and recovery point."""
        dx = recovery_point.x - origin.x
        dy = recovery_point.y - origin.y
        
        if dx == 0 or dy % dx != 0:
            raise InvalidPointError("Points do not form a valid integer slope.")
            
        slope = dy // dx
        seed = CryptoEngine.derive_seed(CurveTypes.LINE.value, slope, origin.x, origin.y, password=password)
        return CryptoEngine.generate_keypair(seed, network)