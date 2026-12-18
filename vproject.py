
import json
from datetime import date, timedelta


class Veterinariya:
    def __init__(self):
        self.fayl = "klinika.json"
        try:
            with open(self.fayl, "r", encoding="utf-8") as f:
                self.hayvonlar = json.load(f)
        except (FileNotFoundError, json.JSONDecodeError):
            self.hayvonlar = []

    def saqlash(self):
        with open(self.fayl, "w", encoding="utf-8") as f:
            json.dump(self.hayvonlar, f, indent=4, ensure_ascii=False)

    # Uy hayvoni qo'shish
    def qoshish(self):
        hayvon = {
            "nomi": input("Hayvon nomi: "),
            "turi": input("Hayvon turi: "),
            "egasi": input("Egasi ismi: "),
            "telefon": input("Telefon raqami: "),
            "vaksina": input("Vaksina nomi: "),
            "sana": input("Keyingi emlash sanasi (YYYY-MM-DD): ")
        }

        try:
            date.fromisoformat(hayvon["sana"])
        except ValueError:
            print("Sana noto'g'ri kiritildi!")
            return

        self.hayvonlar.append(hayvon)
        self.saqlash()
        print("Ma'lumot saqlandi!")

    # Barcha hayvonlarni ko'rish
    def korish(self):
        for h in self.hayvonlar:
            print(
                f"\nNomi: {h['nomi']}"
                f"\nTuri: {h['turi']}"
                f"\nEgasi: {h['egasi']}"
                f"\nTelefon: {h['telefon']}"
                f"\nVaksina: {h['vaksina']}"
                f"\nKeyingi emlash: {h['sana']}"
            )

    # Emlash muddati yaqinlashganlar
    def tekshirish(self):
        bugun = date.today()
        chegara = bugun + timedelta(days=7)

        for h in self.hayvonlar:
            sana = date.fromisoformat(h["sana"])

            if bugun <= sana <= chegara:
                print(f"{h['nomi']} - emlash muddati: {sana}")


# Asosiy dastur
klinika = Veterinariya()

while True:
    print("\n--- VETERINARIYA KLINIKASI ---")
    print("1. Hayvon qo'shish")
    print("2. Hayvonlarni ko'rish")
    print("3. Emlash muddatini tekshirish")
    print("0. Chiqish")

    tanlov = input("Tanlang: ")

    if tanlov == "1":
        klinika.qoshish()
    elif tanlov == "2":
        klinika.korish()
    elif tanlov == "3":
        klinika.tekshirish()
    elif tanlov == "0":
        print("Dastur tugadi!")
        break
    else:
        print("Noto'g'ri tanlov!")
