def talaba_qoshish(royxat, ism, baholar):
    talaba = {
        "ism": ism,
        "baholar": baholar
    }
    royxat.append(talaba)


def orta_baho_hisobla(baholar):
    if len(baholar) == 0:
        return 0
    return sum(baholar) / len(baholar)


def natija_chiqarish(royxat):
    for talaba in royxat:
        orta = orta_baho_hisobla(talaba["baholar"])
        print(f"Ism: {talaba['ism']}")
        print(f"O‘rtacha baho: {orta:.2f}")
        if orta >= 80:
            print("Natija: A’lo")
        elif orta >= 60:
            print("Natija: Yaxshi")
        else:
            print("Natija: Qoniqarsiz")
        print("-" * 30)


talabalar = []

talaba_qoshish(talabalar, "Ali", [90, 85, 88])
talaba_qoshish(talabalar, "Vali", [60, 55, 70])
talaba_qoshish(talabalar, "Hasan", [40, 50, 45])

natija_chiqarish(talabalar)
