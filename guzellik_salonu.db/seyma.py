from database import baglanti_kur


# 1. PERSONEL LİSTELEME
def personelleri_listele():
    baglanti = baglanti_kur()

    cursor = baglanti.execute("""
        SELECT personel_id, ad, soyad, uzmanlik_alani, maas
        FROM personeller
        ORDER BY ad ASC
    """)

    print("\n--- PERSONEL LİSTESİ ---")

    for personel in cursor.fetchall():
        print(personel)

    baglanti.close()


# 2. HİZMET LİSTELEME
def hizmetleri_listele():
    baglanti = baglanti_kur()

    cursor = baglanti.execute("""
        SELECT hizmet_id, hizmet_adi, fiyat, sure_dakika
        FROM hizmetler
        ORDER BY fiyat ASC
    """)

    print("\n--- HİZMET LİSTESİ ---")

    for hizmet in cursor.fetchall():
        print(hizmet)

    baglanti.close()


# 3. INNER JOIN
# Randevusu bulunan müşterileri ve personelleri gösterir.
def randevu_personel_bilgileri():
    baglanti = baglanti_kur()

    cursor = baglanti.execute("""
        SELECT
            r.randevu_id,
            m.ad || ' ' || m.soyad AS musteri,
            p.ad || ' ' || p.soyad AS personel,
            r.randevu_tarihi,
            r.randevu_saati
        FROM randevular r
        INNER JOIN musteriler m
            ON r.musteri_id = m.musteri_id
        INNER JOIN personeller p
            ON r.personel_id = p.personel_id
        ORDER BY r.randevu_tarihi
    """)

    print("\n--- RANDEVU VE PERSONEL BİLGİLERİ (INNER JOIN) ---")

    for kayit in cursor.fetchall():
        print(kayit)

    baglanti.close()


# 4. LEFT JOIN
# Randevulara bağlı hizmetleri gösterir.
# Hizmeti olmayan randevular da listede kalır.
def randevu_hizmet_bilgileri():
    baglanti = baglanti_kur()

    cursor = baglanti.execute("""
        SELECT
            r.randevu_id,
            m.ad || ' ' || m.soyad AS musteri,
            h.hizmet_adi,
            rh.uygulanan_fiyat
        FROM randevular r
        LEFT JOIN musteriler m
            ON r.musteri_id = m.musteri_id
        LEFT JOIN randevu_hizmetleri rh
            ON r.randevu_id = rh.randevu_id
        LEFT JOIN hizmetler h
            ON rh.hizmet_id = h.hizmet_id
        ORDER BY r.randevu_id
    """)

    print("\n--- RANDEVU VE HİZMET BİLGİLERİ (LEFT JOIN) ---")

    for kayit in cursor.fetchall():
        print(kayit)

    baglanti.close()


# PROGRAMIN ÇALIŞTIRILDIĞI BÖLÜM
if __name__ == "__main__":

    print("GÜZELLİK SALONU YÖNETİM SİSTEMİ")
    print("ŞEYMA'NIN PERSONEL VE HİZMET MODÜLÜ")

    personelleri_listele()
    hizmetleri_listele()
    randevu_personel_bilgileri()
    randevu_hizmet_bilgileri()