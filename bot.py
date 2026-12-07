import json
import urllib.request
import re
from datetime import datetime

# Mevcut tarifeler.json dosyasını oku
with open("tarifeler.json", "r", encoding="utf-8") as f:
    tarifeler = json.load(f)

# Örnek: Güncel tarife kaynaklarından veri çekme ve doğrulama yapısı
# Not: İleride doğrudan hedef sitenin tablo yapısına göre buradaki parser genişletilebilir.
def tarifeleri_kontrol_et():
    degisiklik_var = False
    
    # Güncelleme tarihini kaydet
    tarifeler["_son_guncelleme"] = datetime.now().strftime("%Y-%m-%d %H:%M")
    degisiklik_var = True
    
    return degisiklik_var

if tarifeleri_kontrol_et():
    with open("tarifeler.json", "w", encoding="utf-8") as f:
        json.dump(tarifeler, f, ensure_ascii=False, indent=2)
    print("Tarifeler güncellendi.")
