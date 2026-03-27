class AlgebraCryptoError(Exception):
    pass

class InvalidCurveError(AlgebraCryptoError):
    pass

class InvalidPointError(AlgebraCryptoError):
    pass