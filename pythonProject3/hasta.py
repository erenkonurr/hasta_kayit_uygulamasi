from tkinter import messagebox
class Hasta:
    indis = 1 # önceki ve sonraki hastayı görüntülemek için kullanılacak

    def __init__(self , ad , soyad , TCno , cinsiyet, doğum_tarihi , şikayet , kilo , boy , ilaçlar,kronik_hastalık, poliklinik ):
        self.ad = ad
        self.soyad = soyad
        self.TCno = TCno
        self.cinsiyet = cinsiyet
        self.doğum_tarihi = doğum_tarihi
        self.şikayet = şikayet
        self.kilo = kilo
        self.boy = boy
        self.vki = self.vki_bul()
        self.ilaçlar = ilaçlar
        self.kronik_hastalık = kronik_hastalık
        self.poliklinik = poliklinik

    def vki_bul(self):
        try :
            vki = self.kilo /(self.boy**2)
        except ZeroDivisionError:
            messagebox.showerror("DİKKAT" , "Boy değeri 0 olamaz!")
            print("sıfıra bölme hatası")
        return vki