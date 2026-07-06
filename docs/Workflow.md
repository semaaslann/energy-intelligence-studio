# İş Akışı

## Genel Akış

Energy Intelligence Studio içerik üretim hattı, enerji sektörü verisini güvenilir ve editoryal olarak denetlenmiş Türkçe video içeriğine dönüştürmeyi hedefler. Akışın her aşaması izlenebilir olmalı ve yayınlama kararı insan onayına bağlı kalmalıdır.

```text
Veri Toplama
    -> Analiz
    -> Türkçe Senaryo Üretimi
    -> İnsan Senaryo Onayı
    -> Ses Üretimi
    -> Görsel Üretimi
    -> Video Kompozisyonu
    -> Nihai İnsan Onayı
    -> YouTube Yayını
```

Bu sprintte akış yalnızca dokümante edilir. İş mantığı, dış API entegrasyonu veya otomatik yayınlama eklenmez.

## 1. Veri Toplama

Veri toplama adımı, içerik üretiminde kullanılacak ham bilgileri hazırlar. Erken MVP aşamasında örnek veya statik veri kullanılması tercih edilir. Dış API kullanımı, ayrı karar kaydı ve insan onayı gerektirir.

Bu adımın beklenen çıktısı:

- Ham veri dosyaları
- Kaynak notları
- Veri tarihi ve bağlam bilgisi
- Kaynak güvenilirliği hakkında ön değerlendirme

## 2. Analiz

Analiz adımı, ham veriyi içerik üretimine uygun içgörüye dönüştürür. Amaç, enerji sektörüyle ilgili bilgileri anlaşılır, dengeli ve doğrulanabilir bir çerçeveye oturtmaktır.

Bu adımda dikkat edilmesi gerekenler:

- Teknik iddialar kaynakla desteklenmelidir.
- Belirsiz bilgiler kesin ifade edilmemelidir.
- Güncel ve yüksek etkili bilgiler doğrulanmadan kullanılmamalıdır.
- Yanlış veya çelişkili veri tespit edilirse süreç durdurulmalıdır.

## 3. Türkçe Senaryo Üretimi

Senaryo üretimi, analiz sonucunu Türkçe video anlatısına dönüştürür. Hedef kitle Türkçe konuşan enerji sektörü izleyicisidir.

Senaryo taslağı şunları içerebilir:

- Kısa ve net giriş
- Konunun bağlamı
- Ana bulgular
- Veri destekli açıklamalar
- Belirsizlikler ve riskler
- Dengeli kapanış

Senaryo yapay zeka desteğiyle üretilebilir; ancak doğrudan yayınlanamaz. İnsan editoryal kontrolü zorunludur.

## 4. İnsan Senaryo Onayı

Senaryo onayı, yayın riskini azaltan ilk kritik kontrol noktasıdır. Editör veya yetkili kişi şu başlıkları değerlendirir:

- Dil kalitesi
- Teknik doğruluk
- Kaynak güvenilirliği
- Yanıltıcı ifade riski
- Kanalın yayın çizgisine uygunluk

Onay verilmeden ses üretimi ve video üretim süreci ilerlememelidir.

## 5. Ses Üretimi

Ses üretimi, onaylanmış Türkçe senaryodan anlatım sesi oluşturur. Bu adımda erken MVP için sağlayıcıya bağlı olmayan bir tasarım tercih edilir.

Beklenen kontroller:

- Türkçe telaffuz kalitesi
- Vurgu ve tempo uygunluğu
- Senaryoyla birebir uyum
- Gerektiğinde yeniden üretim veya insan düzeltmesi

## 6. Görsel Üretimi

Görsel üretimi, senaryoyu destekleyen görsel varlıkların hazırlanmasını kapsar. Görseller; grafik, tablo, metin bindirme, açıklayıcı sahne, stok varlık veya yapay zeka destekli üretim olabilir.

Görsel çıktılar şu açılardan kontrol edilmelidir:

- Veriyi yanlış temsil etmeme
- Enerji sektörü bağlamına uygunluk
- Telif ve kullanım hakkı riski
- Türkçe metinlerin doğruluğu
- Kanalın görsel kimliğiyle uyum

## 7. Video Kompozisyonu

Video kompozisyonu, ses, görsel, metin ve geçişleri birleştirerek yayın öncesi video taslağı üretir. Bu adım, yayınlama kararından ayrı tutulmalıdır.

Beklenen çıktı:

- Nihai olmayan video taslağı
- Kullanılan varlıkların listesi
- Senaryo, ses ve görsel eşleşme notları
- Kontrol için hazır çıktı dosyası

## 8. Nihai İnsan Onayı

Nihai onay, video yayına gönderilmeden önceki zorunlu duraktır. Bu aşamada video baştan sona izlenir ve şu konular kontrol edilir:

- İçerik doğruluğu
- Ses ve görüntü uyumu
- Yanlış, eksik veya yanıltıcı ifade riski
- Yayın başlığı ve açıklama uygunluğu
- Kanal standartlarına uyum

Onay verilmeden YouTube yayınlama adımı çalıştırılamaz.

## 9. YouTube Yayınlama

YouTube yayınlama yalnızca açık insan onayından sonra yapılabilir. Otomatik yayınlama, otomatik paylaşım veya onayı atlayan herhangi bir gönderim akışı mimari olarak kabul edilmez.

Gelecekte YouTube Publisher modülü eklendiğinde aşağıdaki kurallar korunmalıdır:

- Yayınlama öncesi onay kaydı aranmalıdır.
- Başlık, açıklama ve etiketler insan tarafından kontrol edilmelidir.
- Gizli anahtarlar veya kimlik bilgileri dokümantasyona ya da istemlere eklenmemelidir.
- Yayınlama sonucu izlenebilir şekilde kaydedilmelidir.

## Hata ve Durdurma Noktaları

Süreç aşağıdaki durumlarda durdurulmalıdır:

- Kaynak güvenilirliği belirsizse
- Veri çelişkili veya doğrulanamaz durumdaysa
- Yapay zeka çıktısı teknik hata içeriyorsa
- İnsan onayı eksikse
- Yayınlama için gerekli editoryal kontrol tamamlanmamışsa

Bu yaklaşım, üretim hızını artırırken editoryal sorumluluğun insanda kalmasını sağlar.
