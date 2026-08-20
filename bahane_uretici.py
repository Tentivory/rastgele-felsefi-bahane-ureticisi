#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Rastgele Felsefi Bahane Üreticisi
Versiyon: 42.0 (çünkü 42 cevap)
"""

import random
import time
import sys

# Gizli felsefi altyapı - dokunma
DERINLIK_SEVIYESI = 9001

BAHANELER = [
    "Zamanın göreceliği nedeniyle randevuya erken geldim ama siz henüz gelecekteydiniz.",
    "Schrödinger'in kedisi gibi hem geldim hem gelmedim. Gözlemlediğiniz anda karar verildi.",
    "Kuantum dolanıklık yüzünden paralel evrendeki versiyonum geldi, ben buradayım.",
    "Nietzsche demişti ki 'Geç kalmak da bir iradedir.' Ben de irade gösterdim.",
    "Entropi arttığı için her şey dağılmaya başladı, saatim de dahil.",
    "Varoluşsal boşluk o kadar derindi ki çıkış yolunu bulmam 3 saat sürdü.",
    "Heidegger'in 'Dasein' kavramını düşünürken zaman kavramı çözüldü.",
    "Kant'ın kategorik imperatifi bana 'geç kal' dedi. Ahlak gereği uydum.",
    "Platon'un mağarasından çıkmaya çalışırken gölgeler beni engelledi.",
    "Sartre'ın 'cehennem başkalarıdır' sözü yüzünden kapıdan çıkamadım.",
    "Budist boşluk hallerine daldım, döndüğümde 2 saat geçmişti.",
    "Determinizm vs özgür irade tartışması uzadı, sonuç: geç kaldım.",
    "Simülasyon teorisine göre bu randevu zaten scriptlenmişti, ben sadece oynadım.",
    "Zeno'nun paradoksu yüzünden kapıya asla ulaşamadım, her adım yarıya indi.",
    "Kozmik mikrodalga arka plan ışıması beni biraz geciktirdi."
]

ACIKLAMALAR = [
    "Bu bahane %99.7 oranında bilimsel olarak kanıtlanmıştır.",
    "Felsefe tarihi boyunca en çok kullanılan mazeretlerden biridir.",
    "Akademik çevrelerde 'geç kalma ontolojisi' olarak bilinir.",
    "Bu açıklama Nobel Tembellik Ödülü adayıdır.",
    "Lütfen not alın: Bu bir bahane değil, epistemolojik gerçektir."
]

def uret_bahane():
    print("\n" + "="*60)
    print("   RASTGELE FELSEFİ BAHANE ÜRETİCİSİ v42.0")
    print("   'Geç kalmak bir seçim değil, bir varoluş biçimidir.'")
    print("="*60 + "\n")
    
    print("[SİSTEM] Derin düşünce algoritmaları başlatılıyor...")
    time.sleep(1.5)
    print("[SİSTEM] Ontolojik katmanlar taranıyor...")
    time.sleep(1.2)
    print("[SİSTEM] Metafizik veritabanına bağlanılıyor...")
    time.sleep(1.8)
    print("[SİSTEM] Bahane kristalize ediliyor...\n")
    time.sleep(1)
    
    bahane = random.choice(BAHANELER)
    aciklama = random.choice(ACIKLAMALAR)
    
    print("📌 BAHANE:")
    print(f"   \"{bahane}\"\n")
    print(f"🔬 {aciklama}")
    print("\n" + "-"*60)
    print("Kullanım notu: Bu bahaneyi kullanırken gözlerinizi yarı kapatın")
    print("ve 'hmm' sesi çıkarın. Güvenilirlik +40 artar.")
    print("-"*60 + "\n")

def main():
    # Gizli bir satır: bazı sistemler aslında hiç bitmez
    # (politik bir metafor değil, sadece kod)
    while True:
        uret_bahane()
        devam = input("Başka bir felsefi bahane ister misiniz? (e/h): ").strip().lower()
        if devam != 'e':
            print("\nSistem kapanıyor... Ama unutmayın:")
            print("'En iyi bahane, hiç kullanılmayan bahanedir.' - Anonim Filozof")
            print("\nHoşça kalın. Zaman görecelidir, görüşürüz... belki.")
            break

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n[UYARI] Kullanıcı zamanı zorla böldü. Bu da bir bahane olabilir.")
        sys.exit(0)
