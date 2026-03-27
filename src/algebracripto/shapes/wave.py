import secrets
from ..models import WalletData, CurveTypes, Network
from ..crypto import CryptoEngine, WalletKeys
from ..exceptions import InvalidPointError

class WaveGenerator:
    """Mathematical generator based on trigonometric wave properties."""
    @staticmethod
    def create(amplitude: int, limit: int, network: Network, target_peak: int = 7, password: str = "") -> WalletData:
        """Creates a wallet using wave frequency and amplitude."""
        frequency = secrets.randbelow(limit) + 1
        peak_x = target_peak * frequency
        
        seed = CryptoEngine.derive_seed(CurveTypes.WAVE.value, frequency, amplitude, password=password)
        
        return WalletData(
            recovery_data={"peak_x_coordinate": peak_x},
            keys=CryptoEngine.generate_keypair(seed, network)
        )

    @staticmethod
    def recover(amplitude: int, peak_x_coordinate: int, network: Network, target_peak: int = 7, password: str = "") -> WalletKeys:
        """Recovers the wallet analyzing the corresponding wave peak."""
        if peak_x_coordinate % target_peak != 0:
            raise InvalidPointError("X coordinate does not correspond to a valid peak.")
            
        frequency = peak_x_coordinate // target_peak
        seed = CryptoEngine.derive_seed(CurveTypes.WAVE.value, frequency, amplitude, password=password)
        return CryptoEngine.generate_keypair(seed, network)