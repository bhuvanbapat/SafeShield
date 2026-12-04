"""Scanned UPI QR codes (4 December 2026). Every QR code names a payee, so that alone is not a warning sign;
what is inside the code is. All IDs and names here are invented."""

from backend.text.scams import STRONG, find_signs


def strong(text: str) -> set[str]:
    return {sign.sign for sign in find_signs(text).signs if sign.strength == STRONG}


def test_a_personal_qr_code_alone_has_no_strong_sign():
    assert strong("upi://pay?pa=ravi.kumar@okaxis&pn=Ravi%20Kumar&cu=INR") == set()


def test_a_shop_qr_code_with_an_amount_has_no_strong_sign():
    assert strong("upi://pay?pa=sharmastores@ybl&pn=Sharma%20Stores&mc=5411&am=240&cu=INR") == set()


def test_a_signed_merchant_qr_code_has_no_strong_sign():
    assert strong("upi://pay?pa=merchant.example@icici&pn=Example%20Mart&mc=5411&sign=MEUCIQabc&cu=INR") == set()


def test_a_qr_code_that_promises_a_refund_is_a_strong_sign():
    assert "upi_pay_to_receive" in strong("upi://pay?pa=9812345678@ybl&pn=Refund%20Desk&am=4999&tn=Scan%20to%20receive%20refund")


def test_a_qr_code_whose_payee_claims_to_be_the_rbi_is_a_strong_sign():
    assert "upi_organisation_name" in strong("upi://pay?pa=9812345678@ybl&pn=RBI%20Refund%20Cell&am=10000")


def test_a_message_asking_to_pay_through_a_personal_upi_link_is_still_a_strong_sign():
    assert "payment_handle" in strong("Pay Rs 500 now to confirm your order: upi://pay?pa=ravi.kumar@okaxis&am=500")


def test_a_written_upi_id_with_a_request_for_money_is_unchanged():
    assert "payment_handle" in strong("Send Rs 2000 to ravi.kumar@okaxis today to book your slot.")
