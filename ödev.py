def sihirli_kare_olustur(n):
    """
    N boyutunda sihirli kare oluşturur (N tek sayı olmalı)
    """
    # NxN boyutunda boş matris oluştur
    kare = [[0 for x in range(n)] for y in range(n)]
    
    # Başlangıç pozisyonu: ilk satırın orta sütunu
    satir = 0
    sutun = n // 2
    
    # 1'den n*n'ye kadar sayıları yerleştir
    for sayi in range(1, n * n + 1):
        kare[satir][sutun] = sayi
        
        # Bir sonraki sayının konumunu belirle
        # Bir yukarı, bir sağa git
        yeni_satir = (satir - 1) % n
        yeni_sutun = (sutun + 1) % n
        
        # Eğer o hücre doluysa, mevcut konumun bir altına git
        if kare[yeni_satir][yeni_sutun] != 0:
            yeni_satir = (satir + 1) % n
            yeni_sutun = sutun
        
        satir = yeni_satir
        sutun = yeni_sutun
    
    return kare


def kareyi_yazdir(kare):
    """
    Sihirli kareyi ekrana yazdırır
    """
    n = len(kare)
    
    # Her hücre için maksimum genişliği bul
    max_genislik = len(str(n * n))
    
    print("\nSihirli Kare:")
    print("-" * (n * (max_genislik + 3)))
    
    for satir in kare:
        for sayi in satir:
            print(f"{sayi:>{max_genislik}}", end="  ")
        print()
    
    print("-" * (n * (max_genislik + 3)))


def toplam_kontrol(kare):
    """
    Satır, sütun ve köşegen toplamlarını kontrol eder
    """
    n = len(kare)
    
    # Satır toplamları
    print("\nSatır Toplamları:")
    for i in range(n):
        toplam = sum(kare[i])
        print(f"Satır {i + 1}: {toplam}")
    
    # Sütun toplamları
    print("\nSütun Toplamları:")
    for j in range(n):
        toplam = sum(kare[i][j] for i in range(n))
        print(f"Sütun {j + 1}: {toplam}")
    
    # Köşegen toplamları
    sol_kosegen = sum(kare[i][i] for i in range(n))
    sag_kosegen = sum(kare[i][n - 1 - i] for i in range(n))
    
    print("\nKöşegen Toplamları:")
    print(f"Sol üstten sağ alta: {sol_kosegen}")
    print(f"Sağ üstten sol alta: {sag_kosegen}")


# Ana program
print("=" * 50)
print("SİHİRLİ KARE OLUŞTURMA PROGRAMI")
print("=" * 50)
print("\nÖğrenci: Yiğit Can Ulu")
print("Numara: 24118005")
print("=" * 50)

while True:
    try:
        n = int(input("\nKare boyutunu girin (tek sayı): "))
        
        if n % 2 == 0:
            print("Lütfen tek bir sayı girin!")
            continue
        
        if n < 3:
            print("Boyut en az 3 olmalıdır!")
            continue
        
        # Sihirli kare oluştur
        sihirli_kare = sihirli_kare_olustur(n)
        
        # Kareyi ekrana yazdır
        kareyi_yazdir(sihirli_kare)
        
        # Toplamları kontrol et
        toplam_kontrol(sihirli_kare)
        
        # Devam etmek istiyor mu?
        devam = input("\nBaşka bir kare oluşturmak ister misiniz? (e/h): ")
        if devam.lower() != 'e':
            print("\nProgram sonlandırılıyor...")
            break
            
    except ValueError:
        print("Geçersiz giriş! Lütfen bir sayı girin.")
    except KeyboardInterrupt:
        print("\n\nProgram kullanıcı tarafından sonlandırıldı.")
        break

print("\nİyi günler!")