# Karar Kaydı

## Amaç

Bu dosya, Energy Intelligence Studio projesindeki önemli mimari, ürün ve süreç kararlarını izlemek için kullanılır. Kararlar kısa, açık ve gelecekte gözden geçirilebilir şekilde kaydedilmelidir.

## Başlangıç Kararları

| Karar | Durum | Gerekçe |
| --- | --- | --- |
| Türkçe kanal önceliklidir. | Kabul edildi | Projenin hedef kitlesi Türk enerji sektörü izleyicisidir. |
| Markdown dokümantasyonu Türkçe yazılacaktır. | Kabul edildi | Proje bağlamı ve içerik hedef dili Türkçedir. |
| Python kodu İngilizce yazılacaktır. | Kabul edildi | Kod okunabilirliği, yaygın geliştirme pratiği ve araç uyumluluğu için İngilizce tercih edilir. |
| İnsan onayı olmadan yayınlama yapılmayacaktır. | Kabul edildi | Yanlış, yanıltıcı veya doğrulanmamış içerik yayınlama riski azaltılmalıdır. |
| Dış API entegrasyonlarından önce örnek veya statik veri kullanılacaktır. | Kabul edildi | Erken MVP döneminde mimari sınırlar ve veri modeli dış bağımlılık olmadan doğrulanmalıdır. |
| CI için GitHub Actions kullanılacaktır. | Kabul edildi | Proje GitHub portföyüne uygun, görünür ve standart bir kalite kapısına ihtiyaç duyar. |
| Mimari modüler ajan yaklaşımıyla tasarlanacaktır. | Kabul edildi | Veri, analiz, senaryo, ses, görsel, video ve yayınlama sorumlulukları ayrıştırılmalıdır. |
| Erken MVP döneminde ücretli API kullanılmayacaktır. | Kabul edildi | Maliyet, bağımlılık ve gizli anahtar yönetimi riski erken aşamada düşük tutulmalıdır. |

## Karar Detayları

### Türkçe Kanal Önceliği

Üretilen video içerikleri Türkçe hedef kitleye göre hazırlanacaktır. Senaryo dili, görsel metinler ve yayın açıklamaları Türkçe olacaktır.

### Dokümantasyon Dili

Markdown dokümantasyonu Türkçe tutulacaktır. Bu karar, proje amacının, mimari sınırların ve editoryal kuralların hedef bağlamla uyumlu kalmasını sağlar.

### Kod Dili

Python kodu, değişkenler, fonksiyonlar ve kod yorumları İngilizce olacaktır. Bu karar, teknik okunabilirlik ve genel yazılım ekosistemiyle uyum için alınmıştır.

### İnsan Onayı

Yayınlama, paylaşma veya otomatik gönderim yapan hiçbir özellik insan onayı olmadan çalışmamalıdır. Onay mekanizması, sistemin temel güvenlik sınırıdır.

### Statik Veriyle Başlangıç

İlk MVP çalışmalarında dış API yerine örnek veya statik veri kullanılacaktır. Bu yaklaşım, iş akışının ve mimari sınırların dış bağımlılıklar eklenmeden doğrulanmasını sağlar.

### GitHub Actions

CI süreci için GitHub Actions kullanılacaktır. Başlangıç kapsamı format kontrolü ve test çalıştırma adımlarını içerir. CI değişiklikleri yalnızca ihtiyaç oluştuğunda yapılmalıdır.

### Modüler Ajan Mimarisi

Proje, tek sorumluluk taşıyan modüller ve ajanlar etrafında şekillenecektir. Her ajan belirli bir üretim aşamasından sorumlu olacak, ortak akış ise orkestrasyon katmanında yönetilecektir.

### Ücretli API Kullanımı

Erken MVP döneminde ücretli API kullanılmayacaktır. İleride ücretli veya dış servis entegrasyonu gerekirse karar kaydı, güvenlik değerlendirmesi ve insan onayı gereklidir.

## Gelecekte Eklenecek Kararlar

İlerleyen sprintlerde aşağıdaki konular için ayrı karar kayıtları hazırlanmalıdır:

- Veri kaynağı seçimi
- Yapay zeka sağlayıcısı seçimi
- Ses üretim sağlayıcısı seçimi
- Görsel üretim yaklaşımı
- Video kompozisyon aracı
- Onay sistemi tasarımı
- YouTube yayınlama stratejisi
- Docker ve bulut dağıtım yaklaşımı
