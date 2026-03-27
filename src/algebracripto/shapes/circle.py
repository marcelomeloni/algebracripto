import math
import secrets
from ..models import Point, WalletData, CurveTypes, Network
from ..crypto import CryptoEngine, WalletKeys
from ..exceptions import InvalidPointError

class CircleGenerator:
    """Mathematical generator for deterministic wallets based on Pythagorean triples and circles."""
    @staticmethod
    def create(center: Point, network: Network, password: str = "") -> WalletData:
        """Creates a wallet using a random circle radius originating from the mental center."""
        m = secrets.randbelow(100) + 2
        n = secrets.randbelow(m - 1) + 1
        k = secrets.randbelow(100) + 1
        
        a = (m**2 - n**2) * k
        b = (2 * m * n) * k
        radius = (m**2 + n**2) * k
        
        recovery_pt = Point(center.x + a, center.y + b)
        seed = CryptoEngine.derive_seed(CurveTypes.CIRCLE.value, radius, center.x, center.y, password=password)
        
        return WalletData(
            recovery_data={"recovery_point": recovery_pt},
            keys=CryptoEngine.generate_keypair(seed, network)
        )

    @staticmethod
    def recover(center: Point, recovery_point: Point, network: Network, password: str = "") -> WalletKeys:
        """Recovers a wallet keys pair using the mental center and the pythagorean recovery point."""
        dx = recovery_point.x - center.x
        dy = recovery_point.y - center.y
        r_squared = dx**2 + dy**2
        radius = math.isqrt(r_squared)
        
        if radius**2 != r_squared:
            raise InvalidPointError("Point does not belong to a circle with an integer radius.")
            
        seed = CryptoEngine.derive_seed(CurveTypes.CIRCLE.value, radius, center.x, center.y, password=password)
        return CryptoEngine.generate_keypair(seed, network)