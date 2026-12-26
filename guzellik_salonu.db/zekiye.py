from database import baglanti_kur


# 1. RANDEVU VE HİZMET İLİŞKİLERİ
def randevu_hizmetlerini_listele():
    baglanti = baglanti_kur()

    cursor = baglanti.execute("""
        SELECT
            rh.randevu_id,
            h.hizmet_adi,
            rh.uygulanan_fiyat
        FROM randevu_hizmetleri rh
        INNER JOIN hizmetler h
            ON rh.hizmet_id = h.hizmet_id
        ORDER BY rh.randevu_id
    """)

    print("\n--- RANDEVU HİZMETLERİ ---")
    for kayit in cursor.fetchall():
        print(kayit)

    baglanti.close()


# 2. ÖDEME LİSTESİ
def odemeleri_listele():
    baglanti = baglanti_kur()

    cursor = baglanti.execute("""
        SELECT
            o.odeme_id,
            m.ad || ' ' || m.soyad AS musteri,
            o.tutar,
            o.odeme_yontemi,
            o.odeme_durumu
        FROM odemeler o
        INNER JOIN randevular r
            ON o.randevu_id = r.randevu_id
        INNER JOIN musteriler m
            ON r.musteri_id = m.musteri_id
    """)

    print("\n--- ÖDEME LİSTESİ ---")
    for kayit in cursor.fetchall():
        print(kayit)

    baglanti.close()


# 3. GROUP BY: HİZMETLERE GÖRE TOPLAM SATIŞ
def hizmet_satislari():
    baglanti = baglanti_kur()

    cursor = baglanti.execute("""
        SELECT
            h.hizmet_adi,
            COUNT(rh.randevu_id) AS satis_adedi,
            SUM(rh.uygulanan_fiyat) AS toplam_gelir
        FROM hizmetler h
        INNER JOIN randevu_hizmetleri rh
            ON h.hizmet_id = rh.hizmet_id
        GROUP BY h.hizmet_id, h.hizmet_adi
        HAVING SUM(rh.uygulanan_fiyat) > 0
    """)

    print("\n--- HİZMET SATIŞLARI ---")
    for kayit in cursor.fetchall():
        print(kayit)

    baglanti.close()


# 4. UPDATE: ÖDEME DURUMU GÜNCELLEME
def odeme_guncelle():
    baglanti = baglanti_kur()

    baglanti.execute("""
        UPDATE odemeler
        SET odeme_durumu = 'Odendi'
        WHERE odeme_id = 1
    """)

    baglanti.commit()
    print("\nÖdeme durumu güncellendi.")

    baglanti.close()


# 5. DELETE: ÖDEME SİLME ÖRNEĞİ
# Gerçek veriyi silmemek için işlem geri alınır.
def silme_ornegi():
    baglanti = baglanti_kur()

    baglanti.execute("SAVEPOINT silme_testi")

    baglanti.execute("""
        DELETE FROM odemeler
        WHERE odeme_id = -1
    """)

    baglanti.execute("ROLLBACK TO silme_testi")
    baglanti.execute("RELEASE silme_testi")

    print("\nDELETE sorgusu test edildi. Örnek veriler korundu.")

    baglanti.close()


# 6. ALTER TABLE: TABLOYA YENİ SÜTUN EKLEME
def alter_table_ornegi():
    baglanti = baglanti_kur()

    cursor = baglanti.execute("PRAGMA table_info(musteriler)")
    sutunlar = [sutun[1] for sutun in cursor.fetchall()]

    if "adres" not in sutunlar:
        baglanti.execute("""
            ALTER TABLE musteriler
            ADD COLUMN adres TEXT
        """)
        baglanti.commit()
        print("\nMüşteriler tablosuna adres sütunu eklendi.")
    else:
        print("\nAdres sütunu zaten mevcut.")

    baglanti.close()


if __name__ == "__main__":

    print("GÜZELLİK SALONU YÖNETİM SİSTEMİ")
    print("ZEKİYE'NİN ÖDEME VE RAPORLAMA MODÜLÜ")

    randevu_hizmetlerini_listele()
    odemeleri_listele()
    hizmet_satislari()
    odeme_guncelle()
    silme_ornegi()
    alter_table_ornegi()