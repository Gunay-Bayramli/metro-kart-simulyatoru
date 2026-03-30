#Başlanğıc dəyişənlər
pin = "1234"
balans = 0.0
borc = 0.0
gedis_sayi = 0
gunluk_artirma_cemi = 0.0
gunluk_gedis_cemi = 0
gunluk_odenis_cemi = 0.0
gunluk_endirims_cemi = 0.0
emeliyyatlar = []

# Parametrlər
gunluk_limit = 100.0
tarif_rejimi = "Normal" # Normal, Telebe, Pensiyaci

# 1. PIN Girişi
cehd = 3
while cehd > 0:
    giris_pin = input(f"PIN daxil edin (Cehd: {cehd}): ")
    if giris_pin == pin:
        print("Giris ugurludur!")
        break
    else:
        cehd -= 1
        print("Sehv PIN!")
        if cehd == 0:
            print("Kart bloklandi.")
            sys.exit()

# 2. Əsas Menyu
while True:
    print("\n--- METROKART MENYU ---")
    print(f"Balans: {balans:.2f} AZN | Borc: {borc:.2f} AZN")
    print("1) Balansi goster")
    print("2) Balans artir")
    print("3) Gedis et (Turniket)")
    print("4) Son emeliyyatlar")
    print("5) Gunluk statistika")
    print("6) Parametrler")
    print("0) Cixis")
    
    secim = input("Secim edin: ")

    if secim == "1":
        print(f"Cari balansiniz: {balans:.2f} AZN")
        print(f"Cari borcunuz: {borc:.2f} AZN")

    elif secim == "2":
        try:
            mebleq = float(input("Artirilacaq meblegi daxil edin: "))
            if mebleq <= 0:
                print("Mebleq musbet olmalidir!")
            elif gunluk_artirma_cemi + mebleq > gunluk_limit:
                print(f"Limit asildi! Gunluk qalan limit: {gunluk_limit - gunluk_artirma_cemi:.2f} AZN")
            else:
                gunluk_artirma_cemi += mebleq
                ilkin_mebleq = mebleq
                
                # Borcun odenilmesi
                if borc > 0:
                    if mebleq >= borc:
                        mebleq -= borc
                        borc = 0
                    else:
                        borc -= mebleq
                        mebleq = 0
                
                balans += mebleq
                emeliyyatlar.append(f"Artirma: +{ilkin_mebleq} AZN | Yeni balans: {balans}")
                print(f"Balans artirildi. Yeni balans: {balans:.2f} AZN")
        except ValueError:
            print("Zehmet olmasa reqem daxil edin!")

    elif secim == "3":
        qiymet = 0.40
        endirim = 0.0
        
        # Tarif hesablama
        if tarif_rejimi == "Telebe":
            qiymet = 0.20
        elif tarif_rejimi == "Pensiyaci":
            qiymet = 0.15
        else: # Normal
            gedis_sayi += 1
            if 2 <= gedis_sayi <= 4:
                qiymet = 0.36
                endirim = 0.04
            elif gedis_sayi >= 5:
                qiymet = 0.30
                endirim = 0.10
        
        # Balans yoxlanisi
        if balans >= qiymet:
            balans -= qiymet
            gunluk_gedis_cemi += 1
            gunluk_odenis_cemi += qiymet
            gunluk_endirims_cemi += endirim
            emeliyyatlar.append(f"Gedis: -{qiymet} AZN | Endirim: {endirim} | Balans: {balans:.2f}")
            print(f"Xos gedisler! Odenildi: {qiymet:.2f} AZN")
        elif 0.30 <= balans < qiymet and tarif_rejimi == "Normal":
            cavab = input(f"Balans kifayet deyil. Tecili kecid (10 qepik borc) edilsin? (h/y): ")
            if cavab.lower() == 'h':
                balans = 0
                borc += 0.10
                gunluk_gedis_cemi += 1
                gunluk_odenis_cemi += 0.30
                emeliyyatlar.append(f"Tecili Kecid: -0.30 AZN | Borc: 0.10 | Balans: 0.00")
                print("Tecili kecid aktiv edildi. Borcunuz yarandi.")
        else:
            print("Balans kifayet deyil! Minimum 0.30 AZN lazimdir.")

    elif secim == "4":
        try:
            n = int(input("Son nece emeliyyata baxmaq isteyirsiniz?: "))
            print("\n--- SON EMELIYYATLAR ---")
            for emeliyyat in emeliyyatlar[-n:]:
                print(emeliyyat)
        except ValueError:
            print("Duzgun say daxil edin!")

    elif secim == "5":
        print("\n--- GUNLUK STATISTIKA ---")
        print(f"Gedis sayi: {gunluk_gedis_cemi}")
        print(f"Umumi odenis: {gunluk_odenis_cemi:.2f} AZN")
        print(f"Qazanilan endirim: {gunluk_endirims_cemi:.2f} AZN")
        print(f"Artirilan umumi mebleq: {gunluk_artirma_cemi:.2f} AZN")

    elif secim == "6":
        print("\n1) Gunluk artirma limitini deyis")
        print("2) Tarif rejimini deyis")
        p_secim = input("Seciminiz: ")
        
        if p_secim == "1":
            try:
                yeni_limit = float(input("Yeni limiti daxil edin: "))
                if yeni_limit > 0:
                    gunluk_limit = yeni_limit
                    print("Limit yenilendi.")
            except ValueError:
                print("Yanlis deyer!")
        elif p_secim == "2":
            print("1) Normal | 2) Telebe | 3) Pensiyaci")
            t_secim = input("Rejim secin: ")
            if t_secim == "1": tarif_rejimi = "Normal"
            elif t_secim == "2": tarif_rejimi = "Telebe"
            elif t_secim == "3": tarif_rejimi = "Pensiyaci"
            print(f"Rejim deyisdirildi: {tarif_rejimi}")

    elif secim == "0":
        print("Sistemden cixilir... Sag olun!")
        break
    else:
        print("Yanlis secim! Yeniden cehd edin.")
