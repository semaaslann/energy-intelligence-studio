# Hafıza Bankası

Güncelleme tarihi: 2026-07-06

## Proje Kimliği

Proje adı: Energy Intelligence Studio

Amaç: Türk enerji sektörü için yapay zeka destekli, insan onaylı içerik üretim hattı kurmak.

## Kalıcı Kurallar

- Proje Python ile geliştirilecek.
- Markdown dosyaları Türkçe olacak.
- Kod, değişken ve fonksiyon adları İngilizce olacak.
- Kod yorumları İngilizce olacak.
- Video içerik dili Türkçe olacak.
- İnsan onayı olmadan hiçbir içerik yayınlanmayacak.
- Dış API entegrasyonu açık karar olmadan eklenmeyecek.
- Yayınlama, paylaşma veya otomatik gönderim yapan özellikler insan onayı olmadan uygulanmayacak.
- Erken MVP döneminde ücretli API kullanılmayacak.
- Dış API entegrasyonlarından önce örnek veya statik veri tercih edilecek.

## Mimari Yaklaşım

- Clean Architecture prensipleri izlenecek.
- SOLID prensipleri uygulanacak.
- Modüller tek sorumluluk taşıyacak.
- Kalıtım yerine bileşim tercih edilecek.
- Altyapı bağımlılıkları iş kurallarından ayrılacak.
- Dış servisler port ve adaptör yaklaşımıyla izole edilecek.
- Üretim hattı modüler ajan mimarisiyle tasarlanacak.
- İnsan onayı mimari güvenlik sınırı olarak ele alınacak.
- Önemli kararlar dokümante edilecek.

## Mevcut Durum

Sprint 1 proje iskeleti tamamlandı. Klasör yapısı, başlangıç dokümantasyonu, `.gitignore`, `requirements.txt`, `.env.example`, GitHub Actions iş akışı ve iskelet testi hazırlandı.

Sprint 2 mimari dokümantasyon çalışması tamamlandı. `docs/Architecture.md`, `docs/Workflow.md`, `docs/Project_Roadmap.md` ve `docs/Decision_Log.md` dosyaları oluşturuldu.

Henüz iş kuralı, API entegrasyonu, veri işleme veya yayınlama mantığı yoktur.

## Önemli Kararlar

- Türkçe kanal önceliklidir.
- Markdown dokümantasyonu Türkçe yazılacaktır.
- Python kodu İngilizce yazılacaktır.
- Başlangıç kalite kapısı olarak `black` ve `pytest` kullanılacaktır.
- CI, Python kurulumu, bağımlılık kurulumu, format kontrolü ve test çalıştırma adımlarını içerecektir.
- GitHub Actions CI aracı olarak kullanılacaktır.
- Boş ancak takip edilmesi gereken klasörler `.gitkeep` dosyalarıyla korunacaktır.
- İnsan onayı gerekliliği hem dokümantasyonda hem de örnek ortam değişkenlerinde görünür tutulacaktır.
- YouTube yayınlama yalnızca açık insan onayından sonra ele alınacaktır.
- Erken MVP döneminde ücretli API kullanılmayacaktır.
- İlk Data Agent çalışması örnek veya statik veriyle başlamalıdır.

## Dokümantasyon Haritası

- `docs/Architecture.md`: Sistem mimarisi, modüller, Clean Architecture sınırları ve insan onayı gerekliliği.
- `docs/Workflow.md`: Veri toplamadan YouTube yayınlamaya kadar uçtan uca üretim hattı.
- `docs/Project_Roadmap.md`: Sprint 1 ile Sprint 12 arasındaki plan.
- `docs/Decision_Log.md`: Başlangıç mimari ve ürün kararları.

## Sonraki Bağlam

Bir sonraki çalışma Sprint 3: Data Agent MVP olmalıdır. Kapsam dış API kullanmadan daraltılmalı, örnek veya statik veriyle başlanmalı ve gelecekte gerçek veri kaynaklarının adaptör olarak eklenmesine uygun bir yapı korunmalıdır.

Sprint 3 sırasında iş kuralı eklenmeden önce veri formatı, kaynak güvenilirliği kriterleri ve test yaklaşımı netleştirilmelidir.
