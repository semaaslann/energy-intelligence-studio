# Mimari

## Genel Bakış

Energy Intelligence Studio, Türk enerji sektörü için yapay zeka destekli ve insan onaylı içerik üretim hattı olarak tasarlanır. Proje, içerik üretimini uçtan uca desteklemeyi hedefler; ancak nihai yayın kararı her zaman insanda kalır.

Mimari yaklaşım, Clean Architecture prensiplerine dayanır. İş kuralları, dış servislerden ve altyapı detaylarından bağımsız tutulur. Veri kaynakları, yapay zeka sağlayıcıları, ses üretim araçları, görsel üretim araçları ve yayın kanalları ileride değiştirilebilir adaptörler olarak ele alınacaktır.

Bu sprintte yalnızca mimari dokümantasyon hazırlanır. İş kuralı, dış API entegrasyonu, otomatik yayınlama veya sağlayıcıya özel uygulama eklenmez.

## Katmanlar

```text
Kullanıcı / Editör
       |
       v
Uygulama Akışı ve Ajan Koordinasyonu
       |
       v
Alan Modelleri ve İş Kuralları
       |
       v
Portlar / Arayüzler
       |
       v
Altyapı Adaptörleri
```

### Alan Katmanı

Alan katmanı, projenin temel kavramlarını ve kurallarını temsil eder. İçerik konusu, kaynak veri, analiz sonucu, senaryo taslağı, ses çıktısı, görsel çıktı, video taslağı ve onay durumu gibi kavramlar bu katmanda modellenebilir.

Bu katman dış API, dosya sistemi, veritabanı, yapay zeka sağlayıcısı veya YouTube gibi yayın kanallarına doğrudan bağımlı olmamalıdır.

### Uygulama Katmanı

Uygulama katmanı, üretim hattındaki adımları koordine eder. Veri toplama, analiz, senaryo hazırlama, ses üretimi, görsel üretim, video birleştirme, insan onayı ve yayınlama adımları bu katmanda akış olarak tanımlanır.

Bu katman iş kurallarını çağırır, portları kullanır ve altyapı detaylarını bilmeden süreci yönetir.

### Portlar ve Arayüzler

Portlar, uygulama ve alan katmanlarının dış dünyayla konuşma biçimini tanımlar. Örnek portlar şunlar olabilir:

- Veri kaynağı portu
- Bilgi tabanı portu
- Metin üretim portu
- Ses üretim portu
- Görsel üretim portu
- Video kompozisyon portu
- Onay yönetimi portu
- Yayınlama portu

Portlar, sağlayıcıdan bağımsız sözleşmeler olarak tasarlanmalıdır. Bu sayede erken MVP döneminde statik veya örnek veriler kullanılabilir; ileride dış servisler eklenirse alan kuralları değişmeden kalır.

### Altyapı Katmanı

Altyapı katmanı, dosya sistemi, veri depolama, dış servisler, komut satırı araçları, CI/CD ve yayın kanalları gibi teknik detayları içerir.

Bu katman alan katmanına bağımlı olabilir; ancak alan katmanı altyapıya bağımlı olmamalıdır. Dış servis entegrasyonları yalnızca açık karar, dokümantasyon ve insan onayı sonrasında eklenmelidir.

## Ana Modüller ve Ajanlar

### Pipeline Orchestrator

Üretim hattındaki adımları sıralı ve izlenebilir biçimde koordine eder. Her adımın girdisini, çıktısını ve durumunu takip eder. Onay gerektiren adımlarda süreci durdurur ve insan kararını bekler.

### Data Agent

Enerji sektörüyle ilgili ham verileri toplamaktan sorumludur. İlk MVP aşamasında dış API kullanmadan örnek veya statik veriyle çalışması hedeflenir. İleride dış veri kaynakları eklenirse bu kaynaklar adaptör olarak bağlanmalıdır.

### Analysis Agent

Toplanan verileri yorumlanabilir bilgiye dönüştürür. Eğilimler, riskler, fırsatlar, kaynak güvenilirliği ve içerik açısından önemli noktalar bu modülde değerlendirilebilir.

### Knowledge Base

Doğrulanmış bilgileri, kaynak notlarını, kavram açıklamalarını ve tekrar kullanılabilir bağlamı saklar. Bilgi tabanı, üretilen içeriklerin tutarlılığını artırmak için kullanılacaktır.

### Script Agent

Analiz sonuçlarından Türkçe video senaryosu üretir. Hedef dil Türkçedir. Senaryo; giriş, ana anlatı, veri destekli açıklamalar, dikkat edilmesi gereken belirsizlikler ve kapanış bölümlerini içerebilir.

### Voice Agent

Onaylanmış senaryo metninden ses çıktısı üretmekten sorumludur. Erken aşamada sağlayıcı seçimi yapılmadan arayüz seviyesinde tasarlanmalıdır.

### Visual Agent

Senaryoya uygun görsel ihtiyaçları belirler ve görsel üretim sürecini yönetir. Grafik, tablo, açıklayıcı görsel, sahne planı veya stok varlık kullanımı gibi kararlar insan denetimine açık olmalıdır.

### Video Composer

Onaylanmış ses, görsel ve metin varlıklarını video taslağına dönüştürür. Bu modül, yayınlama kararından ayrı tutulmalıdır.

### Approval System

İnsan onayını merkezi bir mimari gereklilik olarak yönetir. Senaryo, ses, görsel, video taslağı ve yayınlama adımları için onay durumlarını izler. Onay verilmeden yayınlama adımına geçilemez.

### YouTube Publisher

Yalnızca insan onayı almış video paketlerinin YouTube kanalına gönderilmesinden sorumlu olacak gelecekteki modüldür. Bu sprintte yayınlama entegrasyonu veya otomatik gönderim yoktur.

## Temiz Mimari Sınırları

- Alan katmanı dış servisleri bilmez.
- Uygulama katmanı süreci yönetir, sağlayıcı detayı içermez.
- Altyapı adaptörleri port sözleşmelerini uygular.
- Yayınlama, üretim hattından ayrı ve onay kontrollü bir modül olarak kalır.
- Yapay zeka sağlayıcıları, ses araçları ve görsel üretim araçları değiştirilebilir adaptörler olarak ele alınır.
- Testler, iş kurallarını dış servislerden bağımsız doğrulayabilmelidir.

## İnsan Onayı Gerekliliği

İnsan onayı mimarinin temel güvenlik sınırıdır. Aşağıdaki adımlar insan denetimine açık olmalıdır:

- Veri kaynaklarının güvenilirlik değerlendirmesi
- Analiz sonucunun doğruluk kontrolü
- Türkçe senaryo taslağının editoryal kontrolü
- Ses çıktısının kalite kontrolü
- Görsel çıktıların doğruluk ve uygunluk kontrolü
- Nihai video taslağının kontrolü
- YouTube yayınlama kararı

Sistem, onay verilmeden yayınlama işlemi yapmamalıdır. Yayınlama, paylaşma veya otomatik gönderim yapan hiçbir özellik insan onayını atlayamaz.

## Gelecekte Genişletilebilirlik

Mimari, erken MVP döneminde statik veri ve yerel dosya çıktılarıyla başlayacak şekilde tasarlanır. İleride aşağıdaki genişletmeler port ve adaptör yaklaşımıyla eklenebilir:

- Yeni veri kaynakları
- Farklı yapay zeka sağlayıcıları
- Farklı ses üretim motorları
- Farklı görsel üretim yaklaşımları
- Alternatif video kompozisyon araçları
- Ek yayın kanalları
- Bulut depolama ve dağıtım altyapısı
- Daha gelişmiş onay ekranları ve denetim kayıtları

Her genişletme küçük, test edilebilir ve dokümante edilmiş kararlarla yapılmalıdır.
