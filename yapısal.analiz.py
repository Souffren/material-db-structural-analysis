import math

#=========================================
#Malzeme Veritabanı (Liste İçinde Sözlükler)
#=========================================

malzemeler = [
    {"ad": "Çelik St37",         "akma": 235.0, "E":210.0, "Yoğunluk": 7.85},
    {"ad": "Çelik AISI 4140",    "akma": 655.0, "E":210.0, "Yoğunluk":2.81},
    {"ad": "Alüminyum 7075",     "akma": 503.0, "E":71.7,  "Yoğunluk":2.81},
    {"ad": "Titanyum Ti-6Al-d-4V",  "akma":880.0,   "E":113.0,   "Yoğunluk":4.43},
]
def malzeme_listele():
    print("\n---Kayıtlı Malzeme Kütüphanesi---")
    print(f"{'No:':<4} {'Malzeme Adı':<20} {'Akma (MPa)':<12} {'E (GPa)':<10} {'Yoğunluk (g/cm^3)'}") 
    print("-"*65)
    
    for i, m in enumerate(malzemeler, start=1):
        print(f"{i:<4}  {m['ad']:<20}  {m['akma']:<12.1f}  {m['E']:<10.1f}  {m['Yoğunluk']:<.2f}")
        
def yeni_malzeme_ekle():
    print("\n---Yeni Malzeme Ekle---")
    ad =input("Malzeme Adı: ")
    akma=float(input("Malzeme Akma Dayanımı: "))
    E=float(input("Elastisite Modülü (GPA): "))
    Yogunluk=float(input("Yoğunluk (g/cm^3): "))
    
    #Yeni Sözlük Oluşturup Listeye Ekleme
    
    yeni={"ad": ad, "akma":akma, "E":E, "Yoğunluk":Yogunluk}
    malzemeler.append(yeni)
    
    print(f"> '{ad}' Malzeme Kütüphanesine Başarıyla Eklendi. ")
    
def mukavemet_analizi():
    malzeme_listele()
    
    print("\nSeçenekler:")
    print("• Tek malzeme analizi için malzeme numarasını giriniz (örn:1) ")
    print("• Listedeki tüm malzemeleri karşılaştırmak için '0' giriniz ")
    
    
    secim = int(input("Seçiminiz: "))
    cap = float(input("Çubuk Çapı (mm): "))
    uzunluk = float((input("Çubuk Uzunluğu (mm): ")))
    kuvvet_kN = float(input("Çekme Kuvveti (kN): "))
    F=kuvvet_kN*10000
    alan=(math.pi * (cap**2) / 4)
    hacim_cm3 = (alan*uzunluk)/1000
    gerilme=F/alan
    
    
    secilen_liste = malzemeler if secim==0 else [malzemeler[secim-1]]
    
    print("\n" + "=" *82)
    print(f"Analiz Sonuçları | Kesit: {alan:.2f} mm^2 | Oluşan Gerilme: {gerilme:.2f} MPa")
    print("="*82)
    print(f"{'Malzeme':<20} {'Uzama (mm)':<13} {'Emniyet (n)':<13} {'Ağırlık (kg)':<14} {'Durum'}")
    print("-" * 82)

    for m in secilen_liste:
        E_mpa = m["E"] * 1000
        uzama = (F * uzunluk) / (alan * E_mpa)
        emniyet = m["akma"] / gerilme
        agirlik_kg = (hacim_cm3 * m["Yoğunluk"]) / 1000
        
        durum = "GÜVENLİ" if emniyet >= 1.5 else ("RİSKLİ" if emniyet >= 1.0 else "KOPMA!")
        print(f"{m['ad']:<20} {uzama:<13.4f} {emniyet:<13.2f} {agirlik_kg:<14.3f} {durum}")

# ==========================================
# TEST MENÜSÜ3
# ==========================================
while True:
    print("\n1 - Malzeme Kütüphanesini Gör")
    print("2 - Kütüphaneye Yeni Malzeme Ekle")
    print("3 - Mukavemet Analizi Yap (Tekli / Karşılaştırmalı)")
    print("0 - Çıkış")
    
    islem = input("Seçim: ")
    if islem == "1":
        malzeme_listele()
    elif islem == "2":
        yeni_malzeme_ekle()
    elif islem == "3":
        mukavemet_analizi()
    elif islem == "0":
        break


















    
    
    