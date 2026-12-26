import sqlite3

DB_NAME = "guzellik_salonu.db"


def baglanti_kur():
    baglanti = sqlite3.connect(DB_NAME)
    baglanti.execute("PRAGMA foreign_keys = ON")
    return baglanti


def veritabani_olustur():
    baglanti = baglanti_kur()
    cursor = baglanti.cursor()

    # 1. MUSTERILER
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS musteriler (
            musteri_id INTEGER PRIMARY KEY AUTOINCREMENT,
            ad TEXT NOT NULL,
            soyad TEXT NOT NULL,
            telefon TEXT NOT NULL UNIQUE,
            email TEXT UNIQUE,
            kayit_tarihi TEXT DEFAULT CURRENT_DATE
        )
    """)

    # 2. PERSONELLER
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS personeller (
            personel_id INTEGER PRIMARY KEY AUTOINCREMENT,
            ad TEXT NOT NULL,
            soyad TEXT NOT NULL,
            telefon TEXT NOT NULL UNIQUE,
            uzmanlik_alani TEXT NOT NULL,
            maas REAL NOT NULL CHECK (maas >= 0),
            ise_baslama_tarihi TEXT
        )
    """)

    # 3. HIZMETLER
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS hizmetler (
            hizmet_id INTEGER PRIMARY KEY AUTOINCREMENT,
            hizmet_adi TEXT NOT NULL UNIQUE,
            aciklama TEXT,
            fiyat REAL NOT NULL CHECK (fiyat >= 0),
            sure_dakika INTEGER NOT NULL CHECK (sure_dakika > 0)
        )
    """)

    # 4. RANDEVULAR
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS randevular (
            randevu_id INTEGER PRIMARY KEY AUTOINCREMENT,
            musteri_id INTEGER NOT NULL,
            personel_id INTEGER NOT NULL,
            randevu_tarihi TEXT NOT NULL,
            randevu_saati TEXT NOT NULL,
            randevu_durumu TEXT NOT NULL DEFAULT 'Beklemede'
                CHECK (
                    randevu_durumu IN
                    ('Beklemede', 'Onaylandi', 'Tamamlandi', 'Iptal')
                ),

            FOREIGN KEY (musteri_id)
                REFERENCES musteriler(musteri_id),

            FOREIGN KEY (personel_id)
                REFERENCES personeller(personel_id),

            UNIQUE (personel_id, randevu_tarihi, randevu_saati)
        )
    """)

    # 5. RANDEVU_HIZMETLERI
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS randevu_hizmetleri (
            randevu_id INTEGER NOT NULL,
            hizmet_id INTEGER NOT NULL,
            uygulanan_fiyat REAL NOT NULL CHECK (uygulanan_fiyat >= 0),

            PRIMARY KEY (randevu_id, hizmet_id),

            FOREIGN KEY (randevu_id)
                REFERENCES randevular(randevu_id),

            FOREIGN KEY (hizmet_id)
                REFERENCES hizmetler(hizmet_id)
        )
    """)

    # 6. ODEMELER
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS odemeler (
            odeme_id INTEGER PRIMARY KEY AUTOINCREMENT,
            randevu_id INTEGER NOT NULL UNIQUE,
            tutar REAL NOT NULL CHECK (tutar >= 0),
            odeme_tarihi TEXT,
            odeme_yontemi TEXT NOT NULL
                CHECK (odeme_yontemi IN
                ('Nakit', 'Kredi Karti', 'Havale')),
            odeme_durumu TEXT NOT NULL DEFAULT 'Bekliyor'
                CHECK (odeme_durumu IN
                ('Bekliyor', 'Odendi', 'Iade')),

            FOREIGN KEY (randevu_id)
                REFERENCES randevular(randevu_id)
        )
    """)

    # Performans için indeks
    cursor.execute("""
        CREATE INDEX IF NOT EXISTS idx_randevu_tarihi
        ON randevular(randevu_tarihi)
    """)

    baglanti.commit()

    # Oluşturulan tabloları listele
    cursor.execute("""
        SELECT name FROM sqlite_master
        WHERE type = 'table'
        AND name NOT LIKE 'sqlite_%'
        ORDER BY name
    """)

    print("\nOLUSTURULAN TABLOLAR:")
    for tablo in cursor.fetchall():
        print("-", tablo[0])

    # Foreign Key kontrolü
    cursor.execute("PRAGMA foreign_key_check")
    hatalar = cursor.fetchall()

    if not hatalar:
        print("\nForeign Key kontrolü başarılı.")
    else:
        print("\nForeign Key hataları:", hatalar)

    baglanti.close()
    print("\nVeritabanı başarıyla hazırlandı!")


if __name__ == "__main__":
    veritabani_olustur()