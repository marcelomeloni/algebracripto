import hashlib
import ecdsa
from abc import ABC, abstractmethod
from cryptography.hazmat.primitives.asymmetric import ed25519
from cryptography.hazmat.primitives import serialization
from .models import WalletKeys, Network

class KeyGeneratorStrategy(ABC):
    """Abstract base class for network-specific key generation."""
    @abstractmethod
    def generate(self, seed: bytes) -> WalletKeys:
        pass

class EVMGenerator(KeyGeneratorStrategy):
    """Generates EVM compatible keys (secp256k1)."""
    def generate(self, seed: bytes) -> WalletKeys:
        sk = ecdsa.SigningKey.from_string(seed, curve=ecdsa.SECP256k1)
        vk = sk.get_verifying_key()
        return WalletKeys(
            private_key=sk.to_string().hex(),
            public_key=vk.to_string().hex(),
            network=Network.EVM.value
        )

class SolanaGenerator(KeyGeneratorStrategy):
    """Generates Solana compatible keys (Ed25519)."""
    
    @staticmethod
    def _base58_encode(b: bytes) -> str:
        B58_ALPHABET = "123456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz"
        n = int.from_bytes(b, "big")
        res = []
        while n > 0:
            n, r = divmod(n, 58)
            res.append(B58_ALPHABET[r])
        res = "".join(reversed(res))
        
        pad = 0
        for byte in b:
            if byte == 0:
                pad += 1
            else:
                break
        return (B58_ALPHABET[0] * pad) + res

    def generate(self, seed: bytes) -> WalletKeys:
        priv_key = ed25519.Ed25519PrivateKey.from_private_bytes(seed)
        pub_key = priv_key.public_key()
        raw_priv = priv_key.private_bytes(
            encoding=serialization.Encoding.Raw,
            format=serialization.PrivateFormat.Raw,
            encryption_algorithm=serialization.NoEncryption()
        )
        raw_pub = pub_key.public_bytes(
            encoding=serialization.Encoding.Raw,
            format=serialization.PublicFormat.Raw
        )
        
        # As carteiras Solana (como a Phantom) exigem as chaves em formato Base58
        # A Private Key no ecossistema Solana é a junção de raw_priv + raw_pub (64 bytes)
        solana_priv_base58 = self._base58_encode(raw_priv + raw_pub)
        solana_pub_base58 = self._base58_encode(raw_pub)
        
        return WalletKeys(
            private_key=solana_priv_base58,
            public_key=solana_pub_base58,
            network=Network.SOLANA.value
        )

class CryptoEngine:
    """Core cryptography engine managing seeds and delegating key generation."""
    ITERATIONS = 600_000
    FALLBACK_SALT = b"algebracripto_v1_secure_salt"

    @classmethod
    def derive_seed(cls, curve_type: str, *args: int, password: str = "") -> bytes:
        """
        Derive a deterministic seed using PBKDF2 HMAC SHA256.
        Args:
            curve_type: Type of the geometric curve.
            args: Numeric parameters defining the curve.
            password: User password for additional entropy.
        """
        payload = f"{curve_type}:" + ":".join(map(str, args))
        
        salt = hashlib.sha256(password.encode()).digest() if password else cls.FALLBACK_SALT
        
        return hashlib.pbkdf2_hmac(
            hash_name='sha256',
            password=payload.encode(),
            salt=salt,
            iterations=cls.ITERATIONS,
            dklen=32
        )

    @staticmethod
    def generate_keypair(seed: bytes, network: Network = Network.EVM) -> WalletKeys:
        """
        Generate a wallet keypair using the corresponding network factory strategy.
        Args:
            seed: Derived deterministic 32-byte seed.
            network: Target blockchain network.
        """
        strategies = {
            Network.EVM: EVMGenerator(),
            Network.SOLANA: SolanaGenerator()
        }
        
        strategy = strategies.get(network)
        if not strategy:
            raise ValueError(f"Unsupported network architecture: {network}")
            
        return strategy.generate(seed)