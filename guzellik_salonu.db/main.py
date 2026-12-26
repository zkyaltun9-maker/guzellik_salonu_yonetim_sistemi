import fatma
import seyma
import zekiye


def ana_menu():
    while True:
        print("\n================================")
        print(" GÜZELLİK SALONU YÖNETİM SİSTEMİ")
        print("================================")
        print("1 - Müşteri ve Randevu İşlemleri")
        print("2 - Personel ve Hizmet İşlemleri")
        print("3 - Ödeme ve Raporlama İşlemleri")
        print("0 - Çıkış")

        secim = input("\nSeçiminiz: ")

        if secim == "1":
            print("\n--- FATMA'NIN MODÜLÜ ---")
            fatma.musterileri_listele()
            fatma.musteri_arama()
            fatma.musterileri_sirala()
            fatma.randevulari_listele()
            fatma.randevu_filtrele()

        elif secim == "2":
            print("\n--- ŞEYMA'NIN MODÜLÜ ---")
            seyma.personelleri_listele()
            seyma.hizmetleri_listele()
            seyma.randevu_personel_bilgileri()
            seyma.randevu_hizmet_bilgileri()

        elif secim == "3":
            print("\n--- ZEKİYE'NİN MODÜLÜ ---")
            zekiye.randevu_hizmetlerini_listele()
            zekiye.odemeleri_listele()
            zekiye.hizmet_satislari()
            zekiye.odeme_guncelle()
            zekiye.silme_ornegi()
            zekiye.alter_table_ornegi()

        elif secim == "0":
            print("\nProgramdan çıkılıyor. İyi günler!")
            break

        else:
            print("\nGeçersiz seçim! Tekrar deneyin.")


if __name__ == "__main__":
    ana_menu()