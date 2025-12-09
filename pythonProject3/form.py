from tkinter import *
from tkinter import ttk
from tkinter import messagebox
import datetime

class Form:
    def __init__(self):
        self.ekran = Tk()
        self.ekran.geometry("1100x600")
        self.stil = ttk.Style()
        self.açık_gri = "#e9edc9"
        self.uçuk_mavi = "#dad7cd"
        self.arkaplan_rengi = "#778da9"
        self.ekran.config(bg=self.arkaplan_rengi)

        # __________   KULLANILACAK OLAN DEĞİŞKENLER VE LİSTELER TANIMLANIYOR   _____________________
        aylar = ['Ocak', 'Şubat', 'Mart', 'Nisan', 'Mayıs', 'Haziran', 'Temmuz', 'Ağustos', 'Eylül', 'Ekim', 'Kasım', 'Aralık']
        self.gün_değişkeni = IntVar()
        self.ay_değişkeni = StringVar()
        self.yıl_değişkeni = IntVar()
        self.ad_giriş_değişkeni = StringVar()
        self.soyad_giriş_değişkeni = StringVar()
        self.TCno_giriş_değişkeni = StringVar()
        self.şikayet_giriş_değişkeni = StringVar()
        self.kilo_giriş_değişkeni = DoubleVar()
        self.boy_giriş_değişkeni = DoubleVar()
        self.ilaç_giriş_değişkeni = StringVar()
        self.diyabet_değişketni = StringVar()
        self.kalp_değişkeni = StringVar()
        self.tansiyon_değişkeni = StringVar()
        self.poliklinik_değişkeni = StringVar()
        self.cinsiyet_değişkeni = StringVar()
        self.doğum_tarihi_değişkeni = StringVar()


        #_________   HASTA KİMLİK BİLGİLERİ İÇİN WİDGETLER TANIMLANIYOR    _____________
        self.stil.configure('TLabel', background=self.arkaplan_rengi, font=("Arial", 17, "bold"))
        self.stil.configure('a.TSpinbox' , font = ("Arial" , "17"))
        # LabelFrame'lerin arka plan renklerini belirleme
        self.hasta_kimlik_çerçeve = LabelFrame(self.ekran, text="Kimlik Bilgileri", background=self.arkaplan_rengi)
        self.hasta_kimlik_çerçeve.grid(row=0, column=0, padx=10, pady=10)
        self.hasta_klinik_çerçeve = LabelFrame(self.ekran, text="Klinik Bilgiler", bg=self.arkaplan_rengi)
        self.hasta_klinik_çerçeve.grid(row=0, column=1, padx=10, pady=10)

        ad_etiketi = Form.etiket_oluştur(self.hasta_kimlik_çerçeve, "Ad:", 0, 0)
        soyad_etiketi = Form.etiket_oluştur(self.hasta_kimlik_çerçeve, "Soyad:", 1, 0)
        TC_no_etiketi = Form.etiket_oluştur(self.hasta_kimlik_çerçeve, "T.C No:", 2, 0)
        doğum_tarihi_etiketi = Form.etiket_oluştur(self.hasta_kimlik_çerçeve , "Doğum Tarihi:" ,4,0 )
        cinsiyet_etiketi = Form.etiket_oluştur(self.hasta_kimlik_çerçeve , "Cinsiyet:" ,3,0 )

        self.ad_giriş= Form.entry_oluştur(self.hasta_kimlik_çerçeve , self.ad_giriş_değişkeni,0,1,20 )
        self.soyad_giriş = Form.entry_oluştur(self.hasta_kimlik_çerçeve , self.soyad_giriş_değişkeni, 1,1,20)
        self.TC_giriş = Form.entry_oluştur(self.hasta_kimlik_çerçeve , self.TCno_giriş_değişkeni , 2 ,1,20)
        gün_spinbox = Spinbox(self.hasta_kimlik_çerçeve,from_=1 , to =31,  repeatdelay=200,
                              repeatinterval=70, width=4, font=("Arial 15") , wrap=True , textvariable=self.gün_değişkeni)
        gün_spinbox.grid(row=4, column=1, padx=10, pady=10)
        ay_combo_box = ttk.Combobox(self.hasta_kimlik_çerçeve, values=aylar, state='readonly',
                                    font=("Arial 15") , width=7, textvariable=self.ay_değişkeni)
        ay_combo_box.grid(row=4, column=2, padx=10, pady=10);ay_combo_box.current(0);

        tarih = datetime.datetime.now()
        yıl = tarih.year
        yıl_spinbox = Spinbox(self.hasta_kimlik_çerçeve,  repeatdelay=200, from_= yıl-120,to = yıl,
                               repeatinterval=70, width=4, font=("Arial 15") ,textvariable=self.yıl_değişkeni)
        yıl_spinbox.grid(row=4, column=3, padx=10, pady=10)
        self.yıl_değişkeni.set(yıl-10)
        # kullanıcı o anki yılda ise yaşı negtif olmayacak şekilde seçim yapsın
        self.rdbtn_kadın = Radiobutton(self.hasta_kimlik_çerçeve , text = "Kadın" ,bg = self.arkaplan_rengi,
                                       variable=self.cinsiyet_değişkeni, font = ("Arial 15"), value="Kadın")
        self.rdbtn_kadın.grid(row=3, column=1, padx=10, pady=10)
        self.rdbtn_erkek = Radiobutton(self.hasta_kimlik_çerçeve, text="Erkek", bg=self.arkaplan_rengi,
                                       variable=self.cinsiyet_değişkeni, font=("Arial 15"), value="Erkek")
        self.rdbtn_erkek.grid(row=3, column=2, padx=10, pady=10)
        self.rdbtn_kadın.select()
        self.rdbtn_erkek.deselect()


        # ___________     HASTA KLİNİK BİLGİLERİ İÇİN WİDGET'LAR TANIMLANIYOR    ______________
        şikayet_etiketi = Form.etiket_oluştur(self.hasta_klinik_çerçeve, "Şikayet:", 0, 0)
        kilo_etiketi = Form.etiket_oluştur(self.hasta_klinik_çerçeve, "Kilo [Kg]:", 1, 0)
        self.kilo_giriş = Form.entry_oluştur(self.hasta_klinik_çerçeve, self.kilo_giriş_değişkeni, 1, 1, 4, 1)
        boy_etiketi = Form.etiket_oluştur(self.hasta_klinik_çerçeve, "Boy [mt]:", 1, 2)
        self.boy_giriş = Form.entry_oluştur(self.hasta_klinik_çerçeve, self.boy_giriş_değişkeni, 1, 3, 4,1)

        kullanıdığı_ilaçlar_etiketi = Form.etiket_oluştur(self.hasta_klinik_çerçeve, "Kullandığı İlaçlar:", 2, 0)
        kronik_rahatsızlık_etiketi = Form.etiket_oluştur(self.hasta_klinik_çerçeve, "Kronik Rahatsızlık:", 3, 0)
        polşklinik_etiketi = Form.etiket_oluştur(self.hasta_klinik_çerçeve, "Poliklinik:", 4, 0)
        self.şikayet_giriş = Form.entry_oluştur(self.hasta_klinik_çerçeve , self.şikayet_giriş_değişkeni,0,1,20 )
        self.ilaç_giriş = Form.entry_oluştur(self.hasta_klinik_çerçeve, self.ilaç_giriş_değişkeni,2,1,20 )
        self.kalp_chkbtn = Checkbutton(self.hasta_klinik_çerçeve , text = "Kalp" , font = ("Arial 15"),
                                      onvalue = "Kalp, ", offvalue = "",variable=self.kalp_değişkeni , bg = self.arkaplan_rengi)
        self.kalp_chkbtn.grid(row=3, column=1, padx=10, pady=10)
        self.tansiyon_chkbtn = Checkbutton(self.hasta_klinik_çerçeve, text="Tansiyon", font=("Arial 15"),
                                      onvalue="Tansiyon, ", offvalue="", variable=self.tansiyon_değişkeni, bg=self.arkaplan_rengi)
        self.tansiyon_chkbtn.grid(row=3, column=2, padx=10, pady=10)
        self.diyabet_chkbtn = Checkbutton(self.hasta_klinik_çerçeve, text="Diyabet", font=("Arial 15"),
                                      onvalue="Diyabet, ", offvalue="", variable=self.diyabet_değişketni, bg=self.arkaplan_rengi)
        self.diyabet_chkbtn.grid(row=3, column=3, padx=10, pady=10)
        self.poliklinik_giriş = Form.entry_oluştur(self.hasta_klinik_çerçeve, self.poliklinik_değişkeni,4,1,20 )


        #______________ TUŞ FRAME'İ VE TUŞLAR TANIMLANIYOR    ______________________________
        self.tuş_çerçevesi = Frame(self.ekran , bg = self.arkaplan_rengi)
        self.tuş_çerçevesi.grid(row = 1 , column = 0 , padx= 10 , pady = 10 , columnspan = 2 )
        self.önceki_tuşu = Form.tuş_oluştur(self.tuş_çerçevesi , "<<<" , 0,1)
        self.sonrakiki_tuşu = Form.tuş_oluştur(self.tuş_çerçevesi, ">>>", 0, 3)

        self.kaydet_tuşu = Form.tuş_oluştur(self.tuş_çerçevesi , "HASTA\nKAYDET" , 1,0)
        self.güncelle_tuşu = Form.tuş_oluştur(self.tuş_çerçevesi , "KAYIT\nGÜNCELLE" , 1 ,1 )
        self.sil_tuşu = Form.tuş_oluştur(self.tuş_çerçevesi, "KAYIT\nSİL", 1, 2)
        self.temizle_tuşu = Form.tuş_oluştur(self.tuş_çerçevesi, "EKRAN\nTEMİZLE", 1, 3)
        self.vt_sil_tuşu = Form.tuş_oluştur(self.tuş_çerçevesi, "DOSYAYI\nSİL", 1, 4)
        self.çıkış_tuşu = Form.tuş_oluştur(self.tuş_çerçevesi, "PROGRAMDAN\nÇIK", 1, 5)

    def ekran_sil(self):
        self.ilaç_giriş.delete(0, END)
        self.boy_giriş.delete(0, END)
        self.kilo_giriş.delete(0, END)
        self.ad_giriş.delete(0, END)
        self.soyad_giriş.delete(0, END)
        self.TC_giriş.delete(0, END)
        self.poliklinik_giriş.delete(0, END)
        self.şikayet_giriş.delete(0, END)

    def vt_boş_mesajı(self):
        messagebox.showwarning("UYARI","Henüz Veri Tabanında\nHasta Kaydı Yok! ")

    def vt_sil_mesajı(self):
        cevap = messagebox.askyesno("DİKKAT" , "Tüm Hastaların Kaydını İçeren\nVeri Tabanı Dosyası Silinecek\n"
                                          "Emin misiniz ?")
        return cevap

    def hasta_kayıt_silme_onayı(self):
        cevap = messagebox.askyesno("DİKKAT" , "Bu Hastanın Bilgilerini Silmek\nİstediğinizde Emin misiniz?")
        return cevap

    @classmethod
    def etiket_oluştur(cls, ekran, yazı, satır, sütun, yön="E"):
        etiket = ttk.Label(ekran, text=yazı)
        etiket.grid(row=satır, column=sütun, padx=10, pady=10, sticky=yön)
        return etiket

    @classmethod
    def entry_oluştur(cls, ekran , değişken, satır , sütun , en , sütun_kapla=3 ):
        giriş = Entry(ekran , textvariable=değişken , width = en , font = ("Arial 17") )
        giriş.grid(row=satır , column= sütun , padx =10, pady=10, columnspan = sütun_kapla , sticky = "W")
        return giriş

    @classmethod
    def tuş_oluştur(cls,ekran,yazı,satır,sütun):
        tuş = Button(ekran , text = yazı , font=("Arial 17 bold"), bg =  "#e9edc9")
        tuş.grid(row=satır , column = sütun , padx=10 , pady= 10)
        return tuş

    def döngü(self):
        self.ekran.mainloop()

