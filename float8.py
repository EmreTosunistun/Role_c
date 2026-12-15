# float8.py - İskelet (başlangıç iskeletim)

#unpack_float8 , pack_float8 kısımlarıının başlangıcıdır aynı zamanda içerisindee FloatOverflowError'a da yer verdim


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
  

   #add_float8 başlangıcıdır


    def add_float8(a, b):
    """İki 8 bitlik kayan nokta sayıyı (a ve b) bit düzeyinde toplar."""
    sign_a, exp_a, mant_a, zero_a = unpack_float8(a)
    sign_b, exp_b, mant_b, zero_b = unpack_float8(b)

    # Sıfır olma durumu 
    if zero_a and zero_b:
        return 0x00
    if zero_a:
        return pack_float8(sign_b, exp_b, mant_b)
    if zero_b:
        return pack_float8(sign_a, exp_a, mant_a)

    # Üsleri eşitleme 
    if exp_a > exp_b:
        dif = exp_a - exp_b
        mant_b = mant_b >> dif
        exp = exp_a
    elif exp_b > exp_a:
        dif = exp_b - exp_a
        mant_a = mant_a >> dif
        exp = exp_b
    else:
        exp = exp_a

    # Toplama ve Çıkarma
    if sign_a == sign_b:
        res_mant = mant_a + mant_b
        res_sign = sign_a
    else:
        if mant_a > mant_b:
            res_mant = mant_a - mant_b
            res_sign = sign_a
        elif mant_b > mant_a:
            res_mant = mant_b - mant_a
            res_sign = sign_b
        else:
            return 0x00

    if res_mant = 0:
        return 0x00

    # 4 bite geçirme
    while res_mant > 0xF:
        res_mant = res_mant >> 1
        exp += 1

    while res_mant < 0x8:
        res_mant = (res_mant << 1) & 0xF
        exp -= 1

    if res_mant = 0:
        return 0x00

    # Tekrardan 8 bite dönüştürme 
    return pack_float8(res_sign, exp, res_mant)
   

   #float8_to_decimal kısmının başlangıcıdır
   
   
    def float8_to_decimal(byte):
    """8 bitlik  sayıyı ondalıga çevirir."""
    sign, exp, mant, is_zero = unpack_float8(byte)
    if is_zero
        return 0.0

    
    fraction = mant / 16.0
    value = fraction * (2 ** exp)
    return -value if sign = 1 else value

    #Burada yazmış olduğum kodlar ile 8 bitlik kayan nokta sayı sistemini tamamlamış bulunmaktayım