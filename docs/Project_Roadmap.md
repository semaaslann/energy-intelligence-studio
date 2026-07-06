# Proje Yol Haritası

## Genel Yaklaşım

Energy Intelligence Studio küçük, doğrulanabilir ve mimari sınırları net sprintlerle geliştirilecektir. Erken aşamalarda iş kuralları ve dış API entegrasyonları yerine proje iskeleti, mimari netlik, dokümantasyon ve onay mekanizması önceliklidir.

Her sprint sonunda durum dosyaları güncellenmeli, kararlar dokümante edilmeli ve mümkün olan yerlerde testler çalıştırılmalıdır.

## Sprintler

| Sprint | Başlık | Hedef |
| --- | --- | --- |
| Sprint 1 | Proje iskeleti | Temel klasör yapısı, başlangıç dokümantasyonu, kalite araçları ve CI iş akışını hazırlamak. |
| Sprint 2 | Mimari dokümantasyon | Sistem mimarisi, iş akışı, yol haritası ve karar kayıtlarını netleştirmek. |
| Sprint 3 | Data Agent MVP | Dış API kullanmadan örnek veya statik veriyle çalışan ilk veri ajanı tasarımını ve MVP uygulamasını hazırlamak. |
| Sprint 4 | Knowledge Base | Doğrulanmış bilgileri ve kaynak notlarını saklayacak bilgi tabanı yaklaşımını oluşturmak. |
| Sprint 5 | Script Agent | Analiz çıktılarından Türkçe video senaryosu üretecek modülü tasarlamak ve MVP seviyesinde uygulamak. |
| Sprint 6 | Voice Agent | Onaylanmış senaryodan ses üretimini sağlayacak, sağlayıcıdan bağımsız arayüzü ve MVP akışını hazırlamak. |
| Sprint 7 | Visual Agent | Senaryoya uygun görsel ihtiyaçlarını belirleyen ve görsel üretim sürecini yöneten modülü oluşturmak. |
| Sprint 8 | Video Composer | Ses, görsel ve metin varlıklarını video taslağına dönüştüren kompozisyon akışını hazırlamak. |
| Sprint 9 | Approval System | Senaryo, varlık, video ve yayınlama onaylarını izleyen insan onay sistemini kurmak. |
| Sprint 10 | YouTube Publisher | Yalnızca insan onayından sonra çalışacak YouTube yayınlama modülünü tasarlamak ve kontrollü biçimde eklemek. |
| Sprint 11 | CI/CD iyileştirmeleri | Test, format, kalite kapıları ve otomasyon kapsamını olgunlaştırmak. |
| Sprint 12 | Docker ve bulut dağıtımı | Yerel çalışmayı konteynerleştirmek ve bulut ortamına taşınabilir dağıtım yaklaşımını hazırlamak. |

## Öncelik İlkeleri

- İş kuralları mimari sınırlar netleşmeden eklenmemelidir.
- Dış API entegrasyonları açık karar kaydı olmadan başlatılmamalıdır.
- İnsan onayını atlayan hiçbir yayınlama akışı oluşturulmamalıdır.
- Erken MVP döneminde örnek ve statik veri tercih edilmelidir.
- Her yeni modül tek sorumluluk taşımalı ve test edilebilir olmalıdır.
- Dokümantasyon, kodla birlikte güncel tutulmalıdır.

## Yakın Dönem Beklentisi

Sprint 2 tamamlandıktan sonra odak, Sprint 3 kapsamında Data Agent MVP çalışmasına geçmektir. Bu çalışma, dış API kullanmadan yerel örnek veriyle başlamalı ve ileride gerçek veri kaynaklarının adaptör olarak eklenmesine uygun tasarlanmalıdır.
