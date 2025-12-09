


from form import *
from hasta import Hasta # hasta modülünden Hasta clasını import et
import sqlite3

global bağlantı
global imleç

def kaydet():
    global bağlantı
    global imleç
    print("kaydete basıldı")
    vt_oluştur()
    kronik = form1.kalp_değişkeni.get() + form1.diyabet_değişketni.get() + form1.tansiyon_değişkeni.get()
    hasta = Hasta(ad = form1.ad_giriş_değişkeni.get(),
                  soyad = form1.soyad_giriş_değişkeni.get(),
                  TCno = form1.TCno_giriş_değişkeni.get(),
                  cinsiyet = form1.cinsiyet_değişkeni.get(),
                  doğum_tarihi = form1.doğum_tarihi_değişkeni.get(),
                  şikayet = form1.şikayet_giriş_değişkeni.get(),
                  kilo = form1.kilo_giriş_değişkeni.get(),
                  boy = form1.boy_giriş_değişkeni.get(),
                  ilaçlar = form1.ilaç_giriş_değişkeni.get(),
                  kronik_hastalık  = kronik,
                  poliklinik = form1.poliklinik_değişkeni.get())

    imleç.execute("""INSERT INTO hasta_sayfası_1 (AD, SOYAD,TC_NO,CİNSİYET,DOĞUM_TARİHİ,BOY,KİLO,VKİ,KRONİK_HASTALIKLAR,
    İLAÇLAR,POLİKLİNİK , ŞİKAYET , POLİKLİNİK) VALUES ( ? , ? , ? , ? , ? , ? , ? , ? , ? , ? , ? , ? , ?)"""
                  , (hasta.ad , hasta.soyad , hasta.TCno , hasta.cinsiyet , hasta.doğum_tarihi , hasta.boy , hasta.kilo,
                     hasta.vki , hasta.kronik_hastalık , hasta.ilaçlar , hasta.poliklinik , hasta.şikayet , hasta.poliklinik) )
    bağlantı.commit()

def kayıt_sil():
    cevap = form1.hasta_kayıt_silme_onayı()
    if cevap:
        imleç.execute("""DELETE FROM hasta_sayfası_1 WHERE ID = ? """, (Hasta.indis,) )
        imleç.execute("""UPDATE hasta_sayfası_1 SET ID = ID - 1 WHERE ID > ?  """ , (Hasta.indis,))
        bağlantı.commit()
        Hasta.indis -= 1
    else:
        pass

def hasta_güncelle():
    # ad soyad tc ... gibi bilgiler eksik ise uyarı ver
    # tam ise kaydet
    global bağlantı
    global imleç
    try:
        print("Güncelle tuşuna basıldı")
        kronik = form1.kalp_değişkeni.get() + form1.diyabet_değişketni.get() + form1.tansiyon_değişkeni.get()
        ad = form1.ad_giriş_değişkeni.get()
        soyad = form1.soyad_giriş_değişkeni.get()
        TCno = form1.TCno_giriş_değişkeni.get()
        cinsiyet = form1.cinsiyet_değişkeni.get()
        doğum_tarihi = form1.doğum_tarihi_değişkeni.get()
        şikayet = form1.şikayet_giriş_değişkeni.get()
        kilo = form1.kilo_giriş_değişkeni.get()
        boy = form1.boy_giriş_değişkeni.get()
        ilaçlar = form1.ilaç_giriş_değişkeni.get()
        kronik_hastalık = kronik
        poliklinik = form1.poliklinik_değişkeni.get()



        hasta = Hasta(ad,soyad,TCno,cinsiyet,doğum_tarihi,şikayet,kilo,boy,ilaçlar,kronik_hastalık,poliklinik)
        komut =  '''UPDATE hasta_sayfası_1              
             SET AD = ?,
             SOYAD= ?,
             TC_NO = ?,
             CİNSİYET = ?,
             DOĞUM_TARİHİ = ?,
             BOY = ?,
             KİLO = ?,
             VKİ = ?,
             KRONİK_HASTALIKLAR = ?,
             İLAÇLAR = ?,
             POLİKLİNİK = ?,
             ŞİKAYET = ?
             WHERE ID = ?'''

        imleç.execute(komut, (ad,soyad,TCno,cinsiyet,doğum_tarihi,boy,kilo,hasta.vki,
                              kronik_hastalık,ilaçlar,poliklinik,şikayet,Hasta.indis))
        bağlantı.commit()

    except Exception  as hata:
        print("HATA OLUŞTU: " , hata)

def vt_sil():
    global imleç
    global bağlantı
    cevap = form1.vt_sil_mesajı()
    if cevap:
        imleç.execute("""DROP TABLE IF EXISTS hasta_sayfası_1""")
        bağlantı.commit()
    else:
        pass

def önceki():
    global bağlantı
    global imleç
    if vt_boyutu_bul()[0] != 0:
        if Hasta.indis <= 1:
            pass
        else:
            Hasta.indis -= 1
        print(Hasta.indis)
        bilgileri_doldur()
    else:
        form1.vt_boş_mesajı() # veri tabanı boş ise

def sonraki():
    global bağlantı
    global imleç
    if vt_boyutu_bul()[0] != 0:
        vt_eleman_sayısı = vt_boyutu_bul()[0]
        print("VT boyutu:" , vt_eleman_sayısı)
        if Hasta.indis  < vt_eleman_sayısı:
            Hasta.indis += 1
            bilgileri_doldur()
        else:
            print("geçildi")
            pass

        print("hasta indisi:" , Hasta.indis)
    else:
        form1.vt_boş_mesajı() # veri tabanı boş ise

def bilgileri_doldur():
    global bağlantı
    global imleç
    imleç.execute("""SELECT * FROM hasta_sayfası_1 WHERE rowid = (?)""" , (Hasta.indis,))
    alınan_satır = imleç.fetchall()
    print(alınan_satır)
    ad = alınan_satır[0][1]
    soyad = alınan_satır[0][2]
    TCNo = alınan_satır[0][3]
    cinsiyet =alınan_satır[0][4]
    doğum_tarihi =alınan_satır[0][5]
    boy=alınan_satır[0][6]
    kilo=alınan_satır[0][7]
    # vki =alınan_satır[0][8]
    kronik=alınan_satır[0][9]
    ilaçlar=alınan_satır[0][10]
    poliklinik=alınan_satır[0][11]
    şikayet = alınan_satır[0][12]

    form1.ad_giriş_değişkeni.set(ad)
    form1.soyad_giriş_değişkeni.set(soyad)
    form1.TCno_giriş_değişkeni.set(TCNo)
    form1.cinsiyet_değişkeni.set(cinsiyet)

    if cinsiyet == "Kadın":
        form1.rdbtn_kadın.select()
        form1.rdbtn_erkek.deselect()
    else:
        form1.rdbtn_kadın.deselect()
        form1.rdbtn_erkek.select()

    form1.doğum_tarihi_değişkeni.set(doğum_tarihi)
    form1.boy_giriş_değişkeni.set(boy)
    form1.kilo_giriş_değişkeni.set(kilo)

    # checkbuttonların durumu güncelleniyor
    form1.kalp_chkbtn.deselect()
    form1.diyabet_chkbtn.deselect()
    form1.tansiyon_chkbtn.deselect()
    if "Kalp" in kronik:
        form1.kalp_chkbtn.select()
    if "Diyabet" in kronik:
        form1.diyabet_chkbtn.select()
    if "Tansiyon" in kronik:
        form1.tansiyon_chkbtn.select()

    form1.şikayet_giriş_değişkeni.set(şikayet)
    form1.ilaç_giriş_değişkeni.set(ilaçlar)
    form1.poliklinik_değişkeni.set(poliklinik)


def vt_oluştur():
    global bağlantı
    global imleç
    bağlantı = sqlite3.connect("../hasta_bilgileri.db")
    imleç = bağlantı.cursor()
    #imleç.execute("""DROP TABLE hasta_sayfası_1""")
    imleç.execute("""CREATE TABLE IF NOT EXISTS hasta_sayfası_1 (ID INTEGER PRIMARY KEY AUTOINCREMENT , AD TEXT , SOYAD TEXT , TC_NO TEXT,
     CİNSİYET TEXT , DOĞUM_TARİHİ DATE, BOY REAL , KİLO REAL , VKİ REAL, KRONİK_HASTALIKLAR TEXT , 
     İLAÇLAR TEXT , POLİKLİNİK TEXT , ŞİKAYET TEXT )""")
    bağlantı.commit()

def vt_boyutu_bul():
    global bağlantı
    global imleç
    # veri tabanında kayıtlı kaç tane satır olduğunu bulur ve döndürür
    try:
        imleç.execute("""SELECT COUNT(*)  FROM hasta_sayfası_1 """)
        boyut = imleç.fetchone()
        print(boyut[0])
        return boyut[0],
    except sqlite3.OperationalError:
        form1.vt_boş_mesajı()


if __name__ == "__main__":
    form1 = Form()
    form1.kaydet_tuşu.config(command = kaydet)
    form1.güncelle_tuşu.config(command = hasta_güncelle)
    form1.sil_tuşu.config(command = kayıt_sil)
    form1.temizle_tuşu.config(command = lambda: form1.ekran_sil())
    form1.vt_sil_tuşu.config(command = vt_sil)
    form1.önceki_tuşu.config(command= önceki)
    form1.sonrakiki_tuşu.config(command = sonraki)
    form1.çıkış_tuşu.config(command = lambda: form1.ekran.destroy())

    vt_oluştur()
    form1.döngü()



























