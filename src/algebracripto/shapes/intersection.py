import secrets
from ..models import WalletData, CurveTypes, Network
from ..crypto import CryptoEngine, WalletKeys
from ..exceptions import InvalidCurveError, InvalidPointError

class IntersectionGenerator:
    """Mathematical generator based on the intersection point of two linear equations."""
    @staticmethod
    def create(m1: int, m2: int, limit: int, network: Network, password: str = "") -> WalletData:
        """Creates a wallet using an intersection coordinate formed by two given slopes."""
        if m1 == m2:
            raise InvalidCurveError("Parallel lines do not intersect.")
            
        ix = secrets.randbelow(limit)
        iy = secrets.randbelow(limit)
        
        b1 = iy - m1 * ix
        b2 = iy - m2 * ix
        
        seed = CryptoEngine.derive_seed(CurveTypes.INTERSECTION.value, ix, iy, password=password)
        
        return WalletData(
            recovery_data={"intercept_1": b1, "intercept_2": b2},
            keys=CryptoEngine.generate_keypair(seed, network)
        )

    @staticmethod
    def recover(m1: int, m2: int, intercept_1: int, intercept_2: int, network: Network, password: str = "") -> WalletKeys:
        """Recovers the wallet solving the linear system to find the intersection."""
        if m1 == m2:
            raise InvalidCurveError("Parallel lines do not intersect.")
            
        dx = m1 - m2
        db = intercept_2 - intercept_1
        
        if db % dx != 0:
            raise InvalidPointError("Intersection does not result in integer coordinates.")
            
        ix = db // dx
        iy = m1 * ix + intercept_1
        
        seed = CryptoEngine.derive_seed(CurveTypes.INTERSECTION.value, ix, iy, password=password)
        return CryptoEngine.generate_keypair(seed, network)