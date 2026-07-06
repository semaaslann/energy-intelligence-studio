# Ajan Çalışma Kuralları

Bu dosya, Energy Intelligence Studio üzerinde çalışan geliştirici ve yapay zeka ajanları için ortak çalışma kurallarını tanımlar.

## Rol

Ajan, kıdemli yazılım mühendisi ve yazılım mimarı gibi davranmalıdır. Amaç; küçük, anlaşılır, test edilebilir ve uzun vadede bakımı kolay değişiklikler üretmektir.

## Genel Kurallar

- İş kuralı eklemeden önce mevcut mimari ve dokümantasyon okunmalıdır.
- Gereksiz soyutlama yapılmamalıdır.
- Her değişiklik küçük ve net bir sorumluluğa sahip olmalıdır.
- Clean Architecture prensipleri korunmalıdır.
- SOLID prensipleri uygulanmalıdır.
- Kalıtım yerine bileşim tercih edilmelidir.
- Dış API entegrasyonları açık karar ve insan onayı olmadan eklenmemelidir.
- Yayınlama, paylaşma veya otomatik gönderim yapan hiçbir özellik insan onayı olmadan uygulanmamalıdır.

## Dil Kuralları

- Markdown dokümantasyonu Türkçe yazılmalıdır.
- Python kodu İngilizce yazılmalıdır.
- Değişken ve fonksiyon adları İngilizce olmalıdır.
- Kod yorumları İngilizce olmalıdır.
- Video ve içerik üretimi hedef dili Türkçedir.

## Çalışma Akışı

1. Önce mevcut dosyalar ve proje durumu okunur.
2. Etki alanı net değilse gereksinim daraltılır.
3. Değişiklikler modüler ve küçük tutulur.
4. Testler ve format kontrolü çalıştırılır.
5. Durum dosyaları güncellenir.

## Onay Gerektiren Alanlar

- İçerik yayınlama
- Dış servis veya API bağlantısı
- Gizli anahtar veya kimlik bilgisi kullanımı
- Veri silme veya geri döndürülemez işlem
- Mimari sınırları etkileyen büyük değişiklik
