import datetime

GOREV_DOSYASI = "gorevler.txt"

def gorevleri_oku():
    try:
        with open(GOREV_DOSYASI, "r", encoding="utf-8") as f:
            gorevler = []
            for satir in f:
                satir = satir.strip()
                if satir:
                    durum, oncelik, tarih, metin = satir.split("|", 3)
                    gorevler.append({
                        "durum": durum,
                        "oncelik": oncelik,
                        "tarih": tarih,
                        "metin": metin
                    })
        return gorevler
    except FileNotFoundError:
        print("Görev dosyası bulunamadı veya okunamadı. Yeni bir liste oluşturuldu.")
        return []
    except Exception as e:
        print(f"Dosya okuma hatası: {e}")
        return []

def gorevleri_kaydet(gorevler):
    try:
        with open(GOREV_DOSYASI, "w", encoding="utf-8") as f:
            for g in gorevler:
                satir = f"{g['durum']}|{g['oncelik']}|{g['tarih']}|{g['metin']}"
                f.write(satir + "\n")
        print("Görevler başarıyla kaydedildi.")
    except Exception as e:
        print(f"Dosya yazma hatası: {e}")

def gorevleri_listele(gorevler):
    if not gorevler:
        print("Henüz görev bulunmamaktadır.")
    else:
        # Önceliğe göre sıralama: yüksek > orta > düşük
        siralama = {"yüksek": 0, "orta": 1, "düşük": 2}
        gorevler_sirali = sorted(gorevler, key=lambda g: siralama.get(g["oncelik"], 3))
        print("\n--- GÖREV LİSTESİ ---")
        for i, g in enumerate(gorevler_sirali, 1):
            durum = "✅" if g["durum"] == "1" else "❌"
            print(f"{i}. [{durum}] ({g['oncelik']}) {g['tarih']} - {g['metin']}")
        print("--------------------")

def gorev_ekle(gorevler):
    metin = input("Lütfen görevinizi giriniz: ").strip()
    if not metin:
        print("Boş görev eklenemez!")
        return
    oncelik = input("Öncelik (düşük / orta / yüksek): ").strip().lower()
    if oncelik not in ["düşük", "orta", "yüksek"]:
        oncelik = "orta"
    tarih = input("Görev Son Tarih (gg.aa.yyyy): ").strip()
    try:
        datetime.datetime.strptime(tarih, "%d.%m.%Y")
    except ValueError:
        tarih = "-"
    gorevler.append({
        "durum": "0",
        "oncelik": oncelik,
        "tarih": tarih,
        "metin": metin
    })
    print(f"'{metin}' görevi eklendi.")
    gorevleri_kaydet(gorevler)

def gorev_duzenle(gorevler):
    if not gorevler:
        print("Henüz görev yok.")
        return
    gorevleri_listele(gorevler)
    try:
        no = int(input("Düzenlemek istediğiniz görevin numarası: "))
        if no < 1 or no > len(gorevler):
            print("Geçersiz görev numarası!")
            return
        g = gorevler[no-1]
        yeni_metin = input(f"Yeni metin ({g['metin']}): ").strip()
        if yeni_metin: g['metin'] = yeni_metin
        yeni_oncelik = input(f"Yeni öncelik ({g['oncelik']}): ").strip().lower()
        if yeni_oncelik in ["düşük","orta","yüksek"]: g['oncelik'] = yeni_oncelik
        yeni_tarih = input(f"Yeni son tarih ({g['tarih']}): ").strip()
        if yeni_tarih:
            try:
                datetime.datetime.strptime(yeni_tarih, "%d.%m.%Y")
                g['tarih'] = yeni_tarih
            except ValueError:
                pass
        print("Görev başarıyla güncellendi.")
        gorevleri_kaydet(gorevler)
    except ValueError:
        print("Lütfen bir sayı girin!")

def gorev_sil(gorevler):
    if not gorevler:
        print("Henüz görev yok.")
        return
    gorevleri_listele(gorevler)
    try:
        no = int(input("Silmek istediğiniz görevin numarası: "))
        if no < 1 or no > len(gorevler):
            print("Geçersiz görev numarası!")
            return
        silinen = gorevler.pop(no-1)
        print(f"'{silinen['metin']}' görevi silindi.")
        gorevleri_kaydet(gorevler)
    except ValueError:
        print("Lütfen bir sayı girin!")

def gorev_tamamla(gorevler):
    if not gorevler:
        print("Henüz görev yok.")
        return
    gorevleri_listele(gorevler)
    try:
        no = int(input("Tamamlandı olarak işaretlemek istediğiniz görev numarası: "))
        if no < 1 or no > len(gorevler):
            print("Geçersiz görev numarası!")
            return
        gorevler[no-1]['durum'] = "1"
        print("Görev tamamlandı olarak işaretlendi.")
        gorevleri_kaydet(gorevler)
    except ValueError:
        print("Lütfen bir sayı girin!")

def menu():
    gorevler = gorevleri_oku()
    print("To-Do List Uygulamasına Hoş Geldiniz!")
    while True:
        print("\n--- TO-DO LIST UYGULAMASI ---")
        print("1. Görevleri Listele")
        print("2. Yeni Görev Ekle")
        print("3. Görev Düzenle")
        print("4. Görev Sil")
        print("5. Görev Tamamla")
        print("6. Çıkış")
        secim = input("Seçiminiz (1-6): ").strip()
        if secim == "1":
            gorevleri_listele(gorevler)
        elif secim == "2":
            gorev_ekle(gorevler)
        elif secim == "3":
            gorev_duzenle(gorevler)
        elif secim == "4":
            gorev_sil(gorevler)
        elif secim == "5":
            gorev_tamamla(gorevler)
        elif secim == "6":
            print("Programdan çıkılıyor...")
            break
        else:
            print("Geçersiz seçim! Lütfen 1-6 arasında bir sayı girin.")

if __name__ == "__main__":
    menu()
