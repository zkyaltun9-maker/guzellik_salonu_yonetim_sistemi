from database import baglanti_kur


def musterileri_goster():
    baglanti = baglanti_kur()
    cursor = baglanti.cursor()

    cursor.execute("SELECT * FROM musteriler")

    print("\n--- MÜŞTERİLER ---")
    for kayit in cursor.fetchall():
        print(kayit)

    baglanti.close()


def hizmetleri_goster():
    baglanti = baglanti_kur()
    cursor = baglanti.cursor()

    cursor.execute("SELECT * FROM hizmetler")

    print("\n--- HİZMETLER ---")
    for kayit in cursor.fetchall():
        print(kayit)

    baglanti.close()


def randevulari_goster():
    baglanti = baglanti_kur()
    cursor = baglanti.cursor()

    cursor.execute("SELECT * FROM randevular")

    print("\n--- RANDEVULAR ---")
    for kayit in cursor.fetchall():
        print(kayit)

    baglanti.close()


if __name__ == "__main__":
    musterileri_goster()
    hizmetleri_goster()
    randevulari_goster()