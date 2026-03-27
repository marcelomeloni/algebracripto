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
        return WalletKeys(
            private_key=raw_priv.hex(),
            public_key=raw_pub.hex(),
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