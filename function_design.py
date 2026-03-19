
SPECIAL_SYMBOLS = "!@#$%^&*()-_=+[]{};:,.?"


def analyze_password(
    psw,
    min_length=8,
    require_digit=True,
    require_upper=True,
    require_symbol=False,
    banned_words=None,
):
    if require_symbol:
        has_special = any([ch in SPECIAL_SYMBOLS for ch in psw])



