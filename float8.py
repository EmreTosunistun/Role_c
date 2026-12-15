# float8.py - İskelet (başlangıç iskeletim)

class FloatOverflowError(Exception):
    """Üs 3'ün üzerine çıktığında fırlatılır."""
    pass


def unpack_float8(byte):
    """8 bitlik sayıyı (sign, exp, mant, is_zero) olarak ayırır."""
    byte = byte & 0xFF
    if byte == 0x00:
        return 0, -4, 0, True

    sign = (byte >> 7) & 0x1
    exp_excess = (byte >> 4) & 0x7
    mant = byte & 0xF
    exp = exp_excess - 4
    return sign, exp, mant, False


def pack_float8(sign, exp, mant, is_zero=False):
    """(sign, exp, mant) değerini 8 bitlik sayıya çevirir."""
    if is_zero or exp < -4:
        return 0x00
    if exp > 3:
        raise FloatOverflowError("FLOAT OVERFLOW")

    exp_excess = exp + 4
    sign_bit = (sign & 0x1) << 7
    exp_bits = (exp_excess & 0x7) << 4
    mant_bits = mant & 0xF
    return sign_bit | exp_bits | mant_bits