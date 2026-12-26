from database import baglanti_kur


# 1. MÜŞTERİ EKLEME
def musteri_ekle(ad, soyad, telefon, email=None):
    baglanti = baglanti_kur()

    try:
        baglanti.execute("""
            INSERT INTO musteriler (ad, soyad, telefon, email)
            VALUES (?, ?, ?, ?)
        """, (ad, soyad, telefon, email))

        baglanti.commit()
        print("Müşteri başarıyla eklendi.")

    except Exception as hata:
        print("Hata:", hata)

    finally:
        baglanti.close()


# 2. TÜM MÜŞTERİLERİ LİSTELEME (SELECT)
def musterileri_listele():
    baglanti = baglanti_kur()

    cursor = baglanti.execute("""
        SELECT * FROM musteriler
        ORDER BY ad ASC
    """)

    print("\n--- TÜM MÜŞTERİLER ---")

    for musteri in cursor.fetchall():
        print(musteri)

    baglanti.close()


# 3. MÜŞTERİ ARAMA (WHERE)
def musteri_arama():
    baglanti = baglanti_kur()

    cursor = baglanti.execute("""
        SELECT ad, soyad, telefon
        FROM musteriler
        WHERE ad = 'Ayşe'
    """)

    print("\n--- AYŞE İSİMLİ MÜŞTERİLER ---")

    for musteri in cursor.fetchall():
        print(musteri)

    baglanti.close()


# 4. MÜŞTERİLERİ ALFABETİK SIRALAMA (ORDER BY)
def musterileri_sirala():
    baglanti = baglanti_kur()

    cursor = baglanti.execute("""
        SELECT ad, soyad
        FROM musteriler
        ORDER BY ad ASC
    """)

    print("\n--- ALFABETİK MÜŞTERİ LİSTESİ ---")

    for musteri in cursor.fetchall():
        print(musteri)

    baglanti.close()


# 5. RANDEVULARI LİSTELEME
def randevulari_listele():
    baglanti = baglanti_kur()

    cursor = baglanti.execute("""
        SELECT * FROM randevular
        ORDER BY randevu_tarihi ASC
    """)

    print("\n--- RANDEVULAR ---")

    for randevu in cursor.fetchall():
        print(randevu)

    baglanti.close()


# 6. RANDEVU DURUMUNA GÖRE FİLTRELEME
def randevu_filtrele():
    baglanti = baglanti_kur()

    cursor = baglanti.execute("""
        SELECT *
        FROM randevular
        WHERE randevu_durumu = 'Onaylandi'
        ORDER BY randevu_tarihi ASC
    """)

    print("\n--- ONAYLANMIŞ RANDEVULAR ---")

    for randevu in cursor.fetchall():
        print(randevu)

    baglanti.close()


# PROGRAMIN ÇALIŞTIRILDIĞI BÖLÜM
if __name__ == "__main__":

    print("GÜZELLİK SALONU YÖNETİM SİSTEMİ")
    print("FATMA'NIN MÜŞTERİ VE RANDEVU MODÜLÜ")

    musterileri_listele()
    musteri_arama()
    musterileri_sirala()
    randevulari_listele()
    randevu_filtrele()