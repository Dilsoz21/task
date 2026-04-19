from avto_jarima.buzilish import load_buzilishlar
from avto_jarima.hisoblagich import hisobla
from avto_jarima.tulov import chegirma
from datetime import datetime

# Yuklash
buzilishlar = load_buzilishlar("avto_jarima/data/buzilishlar.txt")

print("===== AVTO JARIMA TIZIMI =====")

raqam = input("Davlat raqami: ").replace(" ", "")
guvohnoma = input("Guvohnoma: ")

# Oddiy driver data (demo)
oldingi = 2

print("Tekshirilmoqda...")
print(f"{oldingi} ta ogohlantirish topildi!")

# Tanlash
kod = input("Buzilish kodini kiriting (01-05): ")

buzilish = buzilishlar[kod]

jarima = hisobla(buzilish, oldingi)

sana = datetime.now()

print("\n=== JARIMA ===")
print(f"Nomi: {buzilish['nomi']}")
print(f"Summa: {jarima:,} so'm")

# Chegirma
chegirma_summa, foiz = chegirma(jarima, sana)

print("\nTo'lov variantlari:")
print(f"1. Hozir to'lash ({foiz} chegirma): {chegirma_summa:,}")
print(f"2. To'liq: {jarima:,}")

tanlov = input("Tanlov: ")

if tanlov == "1":
    print("To'lov qilindi ✅")
    print("Kvitansiya: KVT-001.txt")
else:
    print("Keyinroq to'lanadi")

