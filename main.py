class Mahsulot:
    def __init__(self, nomi, narx):
        self.nomi = nomi
        self.narx = narx

    def yetkazib_berish_narxi(self, shahar):
        return 0

    def chegirma_qollash(self, foydalanuvchi):
        return self.narx

    def kafolat_muddati(self):
        return None


class Elektronika(Mahsulot):
    def yetkazib_berish_narxi(self, shahar):
        return 20000 if shahar == "Toshkent" else 30000

    def chegirma_qollash(self, foydalanuvchi):
        if foydalanuvchi == "premium":
            return self.narx * 0.9  
        return self.narx

    def kafolat_muddati(self):
        return "12 oy"


class Kiyim(Mahsulot):
    def yetkazib_berish_narxi(self, shahar):
        return 10000

    def chegirma_qollash(self, foydalanuvchi):
        if foydalanuvchi == "premium":
            return self.narx * 0.95  
        return self.narx


class Kitob(Mahsulot):
    def yetkazib_berish_narxi(self, shahar):
        return 5000

    def chegirma_qollash(self, foydalanuvchi):
        return self.narx 


class Savat:
    def __init__(self):
        self.mahsulotlar = []

    def qoshish(self, mahsulot):
        self.mahsulotlar.append(mahsulot)

    def umumiy_yetkazib_berish(self, shahar):
        jami = 0
        for m in self.mahsulotlar:
            jami += m.yetkazib_berish_narxi(shahar)
        return jami

    def umumiy_chegirmali_narx(self, foydalanuvchi):
        jami = 0
        for m in self.mahsulotlar:
            jami += m.chegirma_qollash(foydalanuvchi)
        return jami


e1 = Elektronika("Smartfon", 3000000)
k1 = Kiyim("Ko'ylak", 150000)
b1 = Kitob("Python o'quv qo'llanma", 80000)

savat = Savat()
savat.qoshish(e1)
savat.qoshish(k1)
savat.qoshish(b1)

print("Umumiy chegirmali narx:", savat.umumiy_chegirmali_narx("premium"))
print("Umumiy yetkazib berish:", savat.umumiy_yetkazib_berish("Toshkent"))
print("Elektronika kafolat muddati:", e1.kafolat_muddati())
print("Kitob kafolat muddati:", b1.kafolat_muddati())
