import float8

# --- TEST 1: Normal Toplama (0x68 + 0x58) ---
a = 0x68  # 2.0
b = 0x58  # 1.0
sonuc = float8.add_float8(a, b)
ondalik = float8.float8_to_decimal(sonuc)

print("Test 1 - Elle beklenen hex: 0x6c, Kodun ürettiği:", hex(sonuc))
print("Test 1 - Elle beklenen ondalık: 3.0, Kodun ürettiği:", ondalik)
assert sonuc == 0x6C
assert ondalik == 3.0

# --- TEST 2: Taşma / Overflow (0x7c + 0x7c) ---
try:
    float8.add_float8(0x7C, 0x7C)
    print("Test 2 - HATA: Overflow bekleniyordu ama hata çıkmadı.")
except float8.FloatOverflowError as e:
    print("Test 2 - Başarılı! Beklenen taşma hatası yakalandı:", e)
    