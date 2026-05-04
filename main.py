#1-m
class Kitob:
    def __init__(self, nomi, narxi):
        self.nomi = nomi
        self.__narxi = narxi

    def chegirma(self, qiymat):
        self.qiymat = qiymat
        self.__narxi -= qiymat

    def info(self):
        print(f"Kitob nomi: {self.nomi} Narxi :{self.qiymat}")

k1 = Kitob("Java Script", 88888)
k1.chegirma(99999)
k1.info()
