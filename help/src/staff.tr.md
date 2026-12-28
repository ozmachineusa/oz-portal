# Ofis Portalı Kılavuzu
> Staff ve Admin için: müşteriler, davetler, ziyaretler, talepler ve dokümanlar

## 1. Roller
Herkes **portal.ozmachineusa.com** adresinden e-posta adresi ve şifresiyle giriş yapar. Kişinin ne gördüğü rolüne bağlıdır. Portal ekranları İngilizcedir; bu kılavuzda buton ve sayfa adları ekranda göründüğü gibi yazılmıştır.

| Rol | Kim | Ne yapabilir |
| Customer | Müşterinin yetkilisi | Yalnız kendi şirketini görür: makineler, dokümanlar, talepler, imzalı servis raporları |
| Tech | Servis teknisyenleri | Ziyaretler, servis formları, makineler (etiket okutma ile), talepler; dokümanları açar |
| Staff | Ofis, satış, depo | Tech'in yaptığı her şey, ayrıca müşteriler, davetler, erişim talepleri, doküman yükleme |
| Admin | Portal sahibi | Staff'ın yaptığı her şey, ayrıca Users sayfası, silme, gönderilmiş raporu düzeltme |

Bu kılavuzda **Yalnız Admin** yazan satırlar Staff hesabında görünmez.

Bilgisayarda menü soldaki dar ikon şerididir. Telefonda ekranın altındaki şerittir; sığmayan sayfalar **More** altında açılır.

## 2. Dashboard
[img: s01_dashboard | Ofis Dashboard'u]

- **Today**: bütün teknisyenler için günün her ziyaretine bir kart: saat, ziyaret türü, müşteri, adres, telefon, notlar ve teknisyen.
- **Dört sayı**: bugünkü ziyaretler, servis formuna girilmemiş günler, açık talepler ve taslak servis raporları. İlgili sayfayı açmak için sayıya basın.
- **Next days**: bütün teknisyenlerin önümüzdeki ziyaretleri.
- **Needs attention**: bekleyen işler tek listede: servis formuna kayıt girilmemiş saha günleri, erişim talepleri, açık müşteri talepleri, yanıtlanmamış Advisor talepleri, henüz imzalanmamış taslaklar ve tamamlanacak kayıtlar.
- **Search**, her sayfanın üstünde: müşteri adı ya da şehir, seri numarası ya da model, rapor numarası ya da kişi adı yazın. Bilgisayarda **/** tuşu ya da Ctrl+K aramayı açar.

[img: s12_search | Search müşterileri, makineleri, raporları ve kişileri bulur]
- **Access requests**: giriş sayfasından hesap isteyen kişiler. Talep olduğunda tablo Dashboard'un en altında görünür.

### Erişim talepleri
[img: s09_access | Erişim talebini onaylama]

1. **Approve** butonuna basın.
2. Ad, e-posta ve telefonu kontrol edin. **Customer company** alanında mevcut müşteriyi seçin ya da yeni müşteri açmak için **+ New customer** seçeneğini bırakın.
3. **Send invitation** butonuna basın. Kişiye davet e-postası gider.

Tanımadığınız bir talep için **Reject** butonuna basın. E-posta gönderilmez.

## 3. Yeni müşteri açmak
Müşteri ilk girişinde makinelerini ve kılavuzlarını bulsun diye şu sırayı izleyin:

1. **Customers**, **Add customer**: şirket adı, adres, telefon.
2. Müşteri sayfasında her makine için **Add machine**: etiketteki model ve seri numarası, kurulum tarihi. Formdaki **Scan the nameplate** bölümü bu alanları bir fotoğraftan doldurur; teknisyen bunu sahada yapabilir.
3. Müşteri sayfasında **Invite user**: yetkilinin adı, e-postası ve telefonu, sonra **Send invitation**.

[img: s02_customers | Customers sayfası, yeni müşteri formu açık]

[img: s03_invite | Müşteri sayfasından müşteri yetkilisini davet etme]

- Davet bağlantısı 24 saat geçerlidir. Süresi dolarsa kişi giriş sayfasını açar, **First time here or forgot your password? Get a sign-in link by e-mail** yazısına basar ve davetin gittiği e-posta adresini yazar: portal daveti yeniden gönderir. Admin ayrıca Users sayfasında **Resend invitation** düğmesine basabilir.
- Kılavuzlar, şemalar ve yedek parça listeleri müşteriye modele göre görünür. Kayıtlı makinesi olmayan müşteri boş bir sayfa görür.
- **Edit customer** adresi ya da telefonu değiştirir. **Delete customer** yalnız Admin içindir.

### Kim davet edildi
[img: s02b_portal | Customers: Portal sütunu kimin davet edildiğini ve kimin giriş yaptığını gösterir]

Customers sayfasındaki **Portal** sütunu her müşterinin durumunu gösterir: **Not invited** (davet edilmedi), **Invited, not signed in** (davet edildi, giriş yapmadı) ya da **Signed in** (giriş yaptı). **Show** altından yalnız bir grubu listeleyebilirsiniz; örneğin kimsenin davet edilmediği müşterileri.

Müşteri sayfasında her portal kullanıcısı e-posta adresi ve aynı durumla listelenir. Müşterinin notlarında bir iletişim e-postası kayıtlıysa **Invite user** formu o adres dolu olarak açılır: **Send invitation** butonuna basmadan önce adresi müşteriyle teyit edin.

Müşteri kullanıcısı da kendi My machines sayfasındaki **Invite a colleague** ile aynı şirketten iş arkadaşlarını davet edebilir. Davet onay beklemeden hemen gider; support@ adresine iki kişinin adını yazan bir e-posta düşer. Yeni kullanıcı müşteri sayfasındaki listede görünür. Portal hesabı olan biri bu yolla davet edilemez; kullanıcıyı Admin, Users sayfasından kaldırır.

### Tamamlanacak kayıtlar (Records to complete)
[img: s10_records | Records to complete: eksik seri numaraları ve kurulum tarihleri]

Customers sayfasındaki **Records to complete** butonu, seri numarası ya da kurulum tarihi olmayan bütün makineleri listeler. Değeri tabloya yazın, hemen kaydedilir; başka bir makineye ait seri numarası kabul edilmez.

- Seri numarası, kılavuzları ve yedek parça listelerini makineyle eşleştirir.
- Kurulum tarihi, ALCOR, GARNET, DELTA ve GEMINI serilerinde yıllık bakım hatırlatmasını başlatır. Tarih yoksa hatırlatma gitmez.
- **Show** altındaki **Customers not invited**, portal kullanıcısı olmayan müşterileri ve kayıtlı e-posta adresini listeler.

## 4. Ziyaret planlama
[img: s04_schedule_form | Hafta sonu hariç, birkaç günlük ziyaret planlama]

1. **Schedule** sayfasını açıp **Schedule visit** butonuna basın ya da takvimde bir güne dokunun. Müşteri sayfasındaki **Schedule visit**, o müşteri seçili olarak açılır.
2. **Customer**, **Visit type**, **Date and time** ve **Duration** alanlarını doldurun.
3. Birden fazla gün için **Days on site** seçin. **On-site days** her günü listeler: çalışılmayan günlerin işaretini kaldırın ya da **Skip weekends** butonuna basın.
4. **Technician** alanında teknisyeni seçin, **Machines** altında makineleri işaretleyin.
5. **Notes** alanına yazın: ziyaret nedeni, götürülecek parçalar, sahadaki yetkili.
6. **Save visit** butonuna basın.

Kartını açmak için takvimdeki ziyarete dokunun: **Service form**, **Done**, **Edit**, **Cancel visit**. **Edit** içinde durumu da geri alabilirsiniz; yanlışlıkla iptal edilen ya da tamamlandı işaretlenen ziyaret için. **Delete** yalnız Admin içindir.

! Teknisyen ziyareti hemen Dashboard'unda görür. Sahadaki bir gün için ABD Doğu saatiyle 18:00'e kadar servis formuna kayıt girilmediyse portal teknisyene e-postayla hatırlatır.

## 5. Requests (Talepler)
[img: s08_requests | Bütün müşterilerin talepleri]

Talepler portala üç yoldan gelir:

| Kaynak | Nereye düşer |
| Müşteri portaldan talep gönderir | **Requests** sayfası ve support@ adresine e-posta |
| Teknisyen servis formunda talep edilen yedek parçaları yazar | **Requests** sayfası; müşteri imzalayınca sales@ ve support@ adreslerine e-posta |
| Bir ziyaretçi herkese açık makine danışmanını (Advisor) kullanır | **Advisor requests** sekmesi ve e-posta: teklif istekleri sales@, fotoğraflı yedek parça istekleri support@ |

Talebin yanındaki parça sayısına basınca talep açılır. Müşterinin çizimden seçtiği her parça; parça numarası, adedi ve parçanın kırmızıyla işaretlendiği çizimle görünür. **Catalog, page N** PDF kataloğu o sayfada açar. **Add photo of this part** gerçek parçanın fotoğrafını parça numarasıyla birlikte ekip için saklar. **Manuals & parts** sayfasındaki **Parts drawings by model**, müşterinin gördüğü çizimleri gösterir.

Çalışırken **Status** alanını güncelleyin: new, in progress, waiting customer, quoted, closed. Müşteri durumu **My requests** sayfasında görür. Müşteri talebi e-postasına ya da Advisor e-postasına verilen yanıt doğrudan gönderen kişiye gider.

! Advisor'ın ziyaretçiye gönderdiği onay e-postasında bir uzmanın genellikle bir iş günü içinde döneceği yazar.

### Advisor talepleri
[img: s11_advisor | Advisor requests: herkese açık Advisor'dan gelen teklif listeleri ve yedek parça talepleri]

Requests sayfasındaki **Advisor requests** sekmesi her teklif listesini ve yedek parça talebini iletişim bilgisi, makineler ya da parçalar ve mesajla gösterir. **Reply by e-mail** e-posta programınızı adres dolu olarak açar. Müşteriye yanıt verildiğinde **Mark as answered** butonuna basın; talep listeden ve Dashboard'dan çıkar. **Show** altındaki **All** yanıtlananları geri getirir.

## 6. Servis raporları
**Service reports** sayfası bütün raporları listeler. Gönderilmiş raporda **Download PDF** ve **E-mail the PDF again** butonları bulunur; ikincisi rapor e-postasını bir kez daha gönderir.

[img: s07_report_admin | Admin'in gördüğü gönderilmiş rapor]

- Rapor her zaman bir teknisyenin (Tech rolündeki bir kullanıcının) adınadır. Formu ofis başlattığında portal planlı ziyaretin teknisyenini alır; teknisyen yoksa önce teknisyeni seçmenizi ister. Bu ad PDF'te ve rapor listesinde görünür.
- Teknisyen yalnız kendi taslağını değiştirir, diğerlerini okur; Staff ve Admin her taslağı değiştirebilir.
- Açık formun üstündeki **Technician (owns this draft)** alanı taslağı başka bir teknisyene devreder.
- Açık bir formdaki **Void draft**, yanlışlıkla başlatılan formu iptal eder.
- **Delete report** (yalnız Admin) bir taslağı ya da iptal edilmiş bir raporu kalıcı olarak siler: iki kez basın. Buton açık formun en altında ve iptal edilmiş raporun üstündedir. Fotoğraflar makinede kalır; imzalanmış raporlar silinemez.
- **Edit report** imzalı raporu yeniden açar. **Save correction & update PDF** sonrasında PDF yeniden oluşturulur; müşterinin imzası ve imza tarihi olduğu gibi kalır. Buradaki **Technician** alanı imzalı raporun teknisyenini değiştirir. **Yalnız Admin.**
- Kaydetmeden önce **Send the revised report by e-mail?** sorusunu yanıtlayın. **Yes, send it** düzeltilmiş PDF'i rapordaki iletişim e-postasına, service@ ve support@ kopyasıyla gönderir; **No, only save** hiçbir şey göndermez. Sonradan **E-mail the PDF again** ile yine gönderebilirsiniz.
- Rapor numaraları 2026 için SR-26xxxx biçimindedir; 2027'de SR-270001'den yeniden başlar.

## 7. Kılavuzlar, şemalar ve yedek parça listeleri
[img: s05_docs_upload | Upload documents ve kapsam tablosu]

1. **Manuals & parts** sayfasını açın. **Upload documents** kartında **Choose PDF files** yazısına basın ya da birkaç dosyayı birden sürükleyip bırakın.
2. Portal her dosyanın adından modeli, türü ve dili okur. Her satırı kontrol edin, gerekiyorsa düzeltin.
3. **Upload all** butonuna basın.

| Dosya adı | Sonuç |
| ALCOR_IV_User_Manual.pdf | ALCOR IV, User manual |
| GEMINI_V_SA_Operator_Manual.pdf | GEMINI V SA, Operator manual |
| GALAXY_II_Pneumatic.pdf | GALAXY II, Pneumatic / hydraulic schematic |
| GARNET_XS4_Electrical.pdf | GARNET XS4, Electrical diagram |
| LEO_X_Spare_Parts.pdf | LEO X, Spare-parts list |

- Bir dosya en fazla 50 MB olabilir.
- Yeni dosya; modeli, türü, dili ve başlığı aynı olan mevcut dosyanın yerine geçer. Eskisi önceki sürüm olarak kalır.
- **Coverage by model** her modelde neyin eksik olduğunu gösterir.
- **All documents** listesindeki **Current** kutusu müşterinin hangi sürümü göreceğini belirler. **Delete** yalnız Admin içindir.

## 8. Users (Yalnız Admin)
[img: s06_users | Users sayfası]

- **Invite user** herhangi bir rolde kişi davet eder: Customer, Tech, Staff ya da Admin.
- Kişinin **Company** ya da **Role** bilgisini doğrudan tabloda değiştirin.
- Henüz giriş yapmamış kişide "Invited …, not signed in yet" notu görünür. **Resend invitation** 24 saat geçerli yeni bir bağlantı gönderir.
- **Guide** sütununda **EN** ya da **TR** düğmesine iki kez basınca kişiye rolünün portal kılavuzu (PDF) o dilde e-postayla gider. Yeni kullanıcılar şifrelerini belirlediklerinde İngilizce kılavuzu kendiliğinden alır.
- **Remove** erişimi hemen kaldırır; onaylamak için iki kez basın. Hiç kullanılmamış hesap silinir. Adı servis raporlarında, ziyaretlerde ya da taleplerde geçen hesap kapatılır ve saklanır; **Restore access** geri açar.

## 9. Portalın gönderdiği e-postalar
| E-posta | Kime | Ne zaman |
| Davet | Davet edilen kişi | Invite user ya da onaylanan erişim talebi |
| Hoş geldin e-postası ve kılavuz (PDF) | Yeni kullanıcı | Bir kez, daveti kabul edip şifresini belirlediğinde |
| Müşteri bir iş arkadaşını davet etti | support@ | Müşteri kullanıcısı **Invite a colleague** ile davet gönderdiğinde |
| Giriş bağlantısı | İlgili kişi | Giriş sayfasından bağlantı istediğinde |
| Servis raporu (PDF) | Müşteri yetkilisi, service@, support@ | Müşteri servis formunu imzaladığında |
| Düzeltilmiş servis raporu (PDF) | Müşteri yetkilisi, service@, support@ | Admin imzalı raporu düzenleyip **Yes, send it** seçtiğinde |
| Talep edilen yedek parçalar | sales@, bilgi için support@ | Müşteri, parça talebi içeren formu imzaladığında |
| Yeni müşteri talebi | support@ | Müşteri portaldan talep gönderdiğinde |
| Servis formu hatırlatması | Teknisyen | ABD Doğu saatiyle 18:00, kayıt girilmemiş saha günü için |
| Advisor teklif isteği | sales@ ve ziyaretçiye onay | Ziyaretçi teklif listesini gönderdiğinde |
| Advisor yedek parça isteği | support@ ve ziyaretçiye onay | Ziyaretçi yedek parça formunu gönderdiğinde |

## 10. Bir şey çalışmadığında
| Duyduğunuz | Yapılacak |
| "Davet gelmedi." | Spam klasörüne bakmasını isteyin. Ardından giriş sayfasında aynı adresle **Get a sign-in link by e-mail** yazısına basabilir. |
| "Bağlantı çalışmıyor." | 24 saatten eskidir ya da daha önce kullanılmıştır. Giriş sayfasında davetin gittiği e-posta adresiyle yeni bağlantı ister; başka bir adres yazarsa erişim talebi formu açılır. |
| "Makine göremiyorum." | Şirkete kayıtlı makine yoktur ya da kişi yanlış şirkete bağlıdır. Müşteri sayfasını kontrol edin (Admin: Users sayfası). |
| "Kılavuz yok." | **Coverage by model** tablosuna bakın; o modelin dosyasını yükleyin. |
| "Rapor PDF'i gelmedi." | Raporu açıp **E-mail the PDF again** butonuna basın. Rapordaki e-posta adresi yanlışsa önce Admin düzeltir. |
| Raporda hata var. | Admin **Edit report** bağlantısını kullanır. |
| Raporda yanlış teknisyen yazıyor. | Taslakta: formun üstündeki **Technician (owns this draft)** alanını değiştirin. İmzalı raporda: Admin **Edit report** ile açar, **Technician** alanını değiştirip kaydeder. |
