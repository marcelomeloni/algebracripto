import pytest
from algebracripto import AlgebraCrypto, Point
from algebracripto.exceptions import InvalidPointError, InvalidCurveError

@pytest.fixture
def crypto():
    return AlgebraCrypto(entropy_limit=10**4)

def test_line_wallet_flow(crypto):
    origin = Point(x=15, y=10)
    wallet = crypto.create_line_wallet(origin)
    
    recovered_keys = crypto.recover_line_wallet(
        origin=origin,
        recovery_point=wallet.recovery_data["recovery_point"]
    )
    
    assert wallet.keys.private_key == recovered_keys.private_key

def test_circle_wallet_flow(crypto):
    center = Point(x=19, y=98)
    wallet = crypto.create_circle_wallet(center)
    
    recovered_keys = crypto.recover_circle_wallet(
        center=center,
        recovery_point=wallet.recovery_data["recovery_point"]
    )
    
    assert wallet.keys.private_key == recovered_keys.private_key

def test_intersection_wallet_flow(crypto):
    wallet = crypto.create_intersection_wallet(m1=2, m2=5)
    
    recovered_keys = crypto.recover_intersection_wallet(
        m1=2, 
        m2=5,
        intercept_1=wallet.recovery_data["intercept_1"],
        intercept_2=wallet.recovery_data["intercept_2"]
    )
    
    assert wallet.keys.private_key == recovered_keys.private_key

def test_intersection_parallel_lines(crypto):
    with pytest.raises(InvalidCurveError):
        crypto.create_intersection_wallet(m1=3, m2=3)

def test_invalid_recovery_point(crypto):
    origin = Point(x=0, y=0)
    invalid_pt = Point(x=1, y=2) 
    
    # Force float slope (dy=2, dx=1 is valid, let's use a non-integer slope scenario like dy=3, dx=2)
    invalid_pt_float_slope = Point(x=2, y=3)
    
    with pytest.raises(InvalidPointError):
        crypto.recover_line_wallet(origin, invalid_pt_float_slope)