from database import baglanti_kur, veritabani_olustur


def id_bul(cursor, tablo, id_sutunu, sutun, deger):
    cursor.execute(
        f"SELECT {id_sutunu} FROM {tablo} WHERE {sutun} = ?",
        (deger,)
    )
    sonuc = cursor.fetchone()

    if sonuc is None:
        raise ValueError(f"{tablo} tablosunda {deger} bulunamadı.")

    return sonuc[0]


def ornek_verileri_ekle():
    veritabani_olustur()
    baglanti = baglanti_kur()
    cursor = baglanti.cursor()

    try:
        # MUSTERILER
        cursor.executemany("""
            INSERT OR IGNORE INTO musteriler
            (ad, soyad, telefon, email)
            VALUES (?, ?, ?, ?)
        """, [
            ("Ayşe", "Yılmaz", "05550000001", "ayse@example.com"),
            ("Elif", "Kaya", "05550000002", "elif@example.com"),
            ("Zeynep", "Demir", "05550000003", "zeynep@example.com"),
            ("Merve", "Çelik", "05550000004", "merve@example.com")
        ])

        # PERSONELLER
        cursor.executemany("""
            INSERT OR IGNORE INTO personeller
            (ad, soyad, telefon, uzmanlik_alani, maas)
            VALUES (?, ?, ?, ?, ?)
        """, [
            ("Selin", "Arslan", "05551111111", "Cilt Bakımı", 30000),
            ("Derya", "Aydın", "05552222222", "Saç Tasarımı", 32000),
            ("Buse", "Şahin", "05553333333", "Manikür", 28000)
        ])

        # HIZMETLER
        cursor.executemany("""
            INSERT OR IGNORE INTO hizmetler
            (hizmet_adi, aciklama, fiyat, sure_dakika)
            VALUES (?, ?, ?, ?)
        """, [
            ("Cilt Bakımı", "Profesyonel cilt bakım uygulaması", 800, 60),
            ("Saç Kesimi", "Kadın saç kesimi", 500, 45),
            ("Manikür", "El ve tırnak bakımı", 400, 30),
            ("Kaş Tasarımı", "Kaş şekillendirme", 250, 20)
        ])

        # RANDEVULAR
        randevu_verileri = [
            ("05550000001", "05551111111", "2026-12-28", "10:00", "Onaylandi"),
            ("05550000002", "05552222222", "2026-12-28", "11:00", "Tamamlandi"),
            ("05550000003", "05553333333", "2026-12-29", "13:00", "Beklemede"),
            ("05550000004", "05551111111", "2026-12-29", "15:00", "Onaylandi")
        ]

        for musteri_tel, personel_tel, tarih, saat, durum in randevu_verileri:
            musteri_id = id_bul(
                cursor, "musteriler", "musteri_id", "telefon", musteri_tel
            )
            personel_id = id_bul(
                cursor, "personeller", "personel_id", "telefon", personel_tel
            )

            cursor.execute("""
                INSERT OR IGNORE INTO randevular
                (musteri_id, personel_id, randevu_tarihi,
                 randevu_saati, randevu_durumu)
                VALUES (?, ?, ?, ?, ?)
            """, (musteri_id, personel_id, tarih, saat, durum))

        # RANDEVU_HIZMETLERI
        hizmet_verileri = [
            ("05550000001", "2026-12-28", "10:00", "Cilt Bakımı", 800),
            ("05550000002", "2026-12-28", "11:00", "Saç Kesimi", 500),
            ("05550000002", "2026-12-28", "11:00", "Manikür", 400),
            ("05550000003", "2026-12-29", "13:00", "Manikür", 400),
            ("05550000004", "2026-12-29", "15:00", "Cilt Bakımı", 800),
            ("05550000004", "2026-12-29", "15:00", "Kaş Tasarımı", 250)
        ]

        for musteri_tel, tarih, saat, hizmet_adi, fiyat in hizmet_verileri:
            cursor.execute("""
                SELECT randevu_id
                FROM randevular
                JOIN musteriler USING (musteri_id)
                WHERE telefon = ?
                AND randevu_tarihi = ?
                AND randevu_saati = ?
            """, (musteri_tel, tarih, saat))

            randevu_id = cursor.fetchone()[0]

            hizmet_id = id_bul(
                cursor, "hizmetler", "hizmet_id", "hizmet_adi", hizmet_adi
            )

            cursor.execute("""
                INSERT OR IGNORE INTO randevu_hizmetleri
                (randevu_id, hizmet_id, uygulanan_fiyat)
                VALUES (?, ?, ?)
            """, (randevu_id, hizmet_id, fiyat))

        # ODEMELER
        odeme_verileri = [
            ("05550000001", "2026-12-28", "10:00", 800, "Kredi Karti", "Odendi"),
            ("05550000002", "2026-12-28", "11:00", 900, "Nakit", "Odendi")
        ]

        for telefon, tarih, saat, tutar, yontem, durum in odeme_verileri:
            cursor.execute("""
                SELECT randevu_id
                FROM randevular
                JOIN musteriler USING (musteri_id)
                WHERE telefon = ?
                AND randevu_tarihi = ?
                AND randevu_saati = ?
            """, (telefon, tarih, saat))

            randevu_id = cursor.fetchone()[0]

            cursor.execute("""
                INSERT OR IGNORE INTO odemeler
                (randevu_id, tutar, odeme_tarihi,
                 odeme_yontemi, odeme_durumu)
                VALUES (?, ?, ?, ?, ?)
            """, (randevu_id, tutar, tarih, yontem, durum))

        baglanti.commit()

        print("\nÖRNEK VERİLER BAŞARIYLA EKLENDİ.")

        for tablo in [
            "musteriler", "personeller", "hizmetler",
            "randevular", "randevu_hizmetleri", "odemeler"
        ]:
            cursor.execute(f"SELECT COUNT(*) FROM {tablo}")
            print(f"{tablo}: {cursor.fetchone()[0]} kayıt")

    except Exception as hata:
        baglanti.rollback()
        print("\nHATA:", hata)

    finally:
        baglanti.close()


if __name__ == "__main__":
    ornek_verileri_ekle()