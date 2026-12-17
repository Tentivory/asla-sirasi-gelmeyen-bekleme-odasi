#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Asla Sırası Gelmeyen Bekleme Odası
Sıran gelmez. Sen beklersin. Kod bekler.
"""

import time
import random
from datetime import datetime

mesajlar = [
    "Sıranız yaklaşıyor... (yalan)",
    "Biraz daha bekleyin, çay demleniyor.",
    "Önünüzde sadece 47 kişi var. 46'sı uyuyor.",
    "Sistem güncelleniyor. Lütfen bekleyin.",
    "Sıranız geldi! ... Şaka şaka.",
    "Hayat bir bekleme odasıdır.",
    "Neden buradasınız?",
    "Kapı açılacak. Bir gün.",
    "Beklemek de bir sanattır.",
    "CPU'nuz dinleniyor, siz de dinlenin."
]

def bekle():
    print("\n" + "="*50)
    print("   ASLA SIRASI GELMEYEN BEKLEME ODASI")
    print("="*50)
    print("Hoş geldiniz. Sıranız alındı.")
    print("Numaranız: SONSUZ")
    print("Lütfen bekleyiniz...\n")
    
    saniye = 0
    try:
        while True:
            saniye += 1
            mesaj = random.choice(mesajlar)
            zaman = datetime.now().strftime("%H:%M:%S")
            print(f"[{zaman}] {saniye}. saniye: {mesaj}")
            time.sleep(1)
    except KeyboardInterrupt:
        print("\n\nBeklemeyi bıraktınız.")
        print("Ama sıra hâlâ gelmedi.")
        print("Geri döneceğinizi biliyoruz.\n")

if __name__ == "__main__":
    bekle()
