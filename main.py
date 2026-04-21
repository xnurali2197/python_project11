class Hayvon:
    def __init__(self, nomi, yoshi, rangi):
        self.nomi = nomi
        self.yoshi = yoshi
        self.rangi = rangi

    def hayvon_haqida(self):
        print(f"Hayvonning nomi: {self.nomi}, yoshi: {self.yoshi}, rangi: {self.rangi}")

class It(Hayvon):
    def __init__(self, nomi, yoshi, rangi, tur_pori):
        super().__init__(nomi, yoshi, rangi)
        self.tur_pori = tur_pori

    def it_haqida(self):
        print(f"Itning nomi: {self.nomi}, yoshi: {self.yoshi}, rangi: {self.rangi}, tur pori: {self.tur_pori}")

class Mushuk(Hayvon):
    def __init__(self, nomi, yoshi, rangi, mushuk_turi):
        super().__init__(nomi, yoshi, rangi)
        self.mushuk_turi = mushuk_turi

    def mushuk_haqida(self):
        print(f"Mushukning nomi: {self.nomi}, yoshi: {self.yoshi}, rangi: {self.rangi}, mushuk turi: {self.mushuk_turi}")

it1 = It("Sharik", 3, "qora", "Doberman")
it1.hayvon_haqida()
it1.it_haqida()

mushuk1 = Mushuk("Murod", 2, "sariq", "Siamese")
mushuk1.hayvon_haqida()
mushuk1.mushuk_haqida()

hayvonlar = [it1, mushuk1]

for hayvon in hayvonlar:
    if isinstance(hayvon, It):
        hayvon.it_haqida()
    elif isinstance(hayvon, Mushuk):
        hayvon.mushuk_haqida()

class Qush(Hayvon):
    def __init__(self, nomi, yoshi, rangi, qush_turi):
        super().__init__(nomi, yoshi, rangi)
        self.qush_turi = qush_turi

    def qush_haqida(self):
        print(f"Qushning nomi: {self.nomi}, yoshi: {self.yoshi}, rangi: {self.rangi}, qush turi: {self.qush_turi}")

qush1 = Qush("Govid", 1, "yashil", "Papuga")
qush1.hayvon_haqida()
qush1.qush_haqida()

hayvonlar.append(qush1)

for hayvon in hayvonlar:
    if isinstance(hayvon, It):
        hayvon.it_haqida()
    elif isinstance(hayvon, Mushuk):
        hayvon.mushuk_haqida()
    elif isinstance(hayvon, Qush):
        hayvon.qush_haqida()