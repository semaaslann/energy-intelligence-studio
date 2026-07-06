# Energy Intelligence Studio

Energy Intelligence Studio, Türk enerji sektörü için yapay zeka destekli içerik üretim hattı olarak tasarlanan uzun vadeli bir Python projesidir.

Bu ilk sprintte yalnızca proje iskeleti, kalite kapıları ve temel dokümantasyon oluşturulmuştur. İş kuralı, dış API entegrasyonu veya yayınlama otomasyonu eklenmemiştir.

## Temel İlkeler

- Proje modüler ve sade tutulacaktır.
- Clean Architecture ve SOLID prensipleri uygulanacaktır.
- Her modül tek bir sorumluluğa sahip olacaktır.
- Kalıtım yerine bileşim tercih edilecektir.
- Önemli teknik kararlar dokümante edilecektir.
- Kod, değişken ve fonksiyon adları İngilizce olacaktır.
- Markdown dosyaları Türkçe yazılacaktır.
- Video içerik dili Türkçe olacaktır.
- İnsan onayı olmadan hiçbir içerik yayınlanmayacaktır.

## Proje Yapısı

```text
.
├── .github/workflows/     # CI iş akışları
├── config/                # Ortamdan bağımsız yapılandırma dosyaları
├── data/
│   ├── raw/               # Ham veri dosyaları
│   └── processed/         # İşlenmiş veri dosyaları
├── docs/                  # Proje dokümantasyonu
├── logs/                  # Çalışma zamanı log dosyaları
├── outputs/               # Üretilen çıktı dosyaları
├── src/                   # Python kaynak kodu
└── tests/                 # Testler
```

## Kurulum

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## Kalite Kontrolleri

```powershell
python -m black --check .
python -m pytest
```

## Sprint 1 Durumu

Sprint 1 kapsamında proje iskeleti, temel kalite araçları, örnek ortam değişkenleri ve GitHub Actions iş akışı hazırlanmıştır.

Daha fazla ayrıntı için [PROJECT_STATUS.md](PROJECT_STATUS.md), [TODO.md](TODO.md) ve [Memory_Bank.md](Memory_Bank.md) dosyalarına bakınız.
