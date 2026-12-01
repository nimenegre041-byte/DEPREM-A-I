# DEPREM AĞI – Çevrimdışı Afet Haberleşme ve Acil Yardım Sistemi

## 1. Problem Tanımı

Depremler, insan hayatını tehdit eden ve haberleşme altyapısında ciddi hasarlara neden olabilen doğal afetlerdir. Deprem sırasında internet bağlantısının kesilmesi, GSM şebekelerinin zarar görmesi ve iletişim ağlarında meydana gelen yoğunluk nedeniyle insanlar yakınlarına ulaşmakta ve yardım çağrısı yapmakta zorluk yaşamaktadır.

Enkaz altında kalan kişilerin konumlarının belirlenememesi, ailelerin yakınlarından haber alamaması ve vatandaşların sığınaklar ile afet toplanma alanlarının konumlarını bilmemesi, afet yönetimi sürecini olumsuz etkilemektedir.

Deprem Ağı, bu problemlere çözüm üretmek amacıyla geliştirilecek bir mobil uygulamadır. Projenin temel amacı, internet ve GSM şebekelerine olan bağımlılığı azaltarak alternatif haberleşme imkânı sunmak, insan hayatının korunmasına katkıda bulunmak ve arama kurtarma çalışmalarını desteklemektir.

## 2. Çözüm Mimarisi

Deprem Ağı, internet bağlantısı bulunmadığında da temel işlevlerini sürdürebilecek şekilde tasarlanacaktır. Merkezi ve merkeziyetsiz haberleşme sistemlerinin bir arada kullanıldığı uygulama aşağıdaki özelliklere sahip olacaktır.

**İnternetsiz haberleşme:** İnternet ve GSM şebekelerinin kesilmesi durumunda yakındaki uyumlu telefonlar arasında doğrudan haberleşme sağlanacaktır. Yardım mesajları cihazdan cihaza aktarılarak ilgili alıcılara ulaştırılmaya çalışılacaktır. Bağlantı bulunmadığında mesajlar güvenli şekilde saklanacak ve uygun bağlantı sağlandığında yeniden gönderilecektir.

**Acil durum bildirimleri:** Kullanıcılar uygulama üzerinden “İyiyim”, “Yardıma İhtiyacım Var” ve “Enkaz Altındayım” seçenekleriyle tek tuşla durum bildirimi yapabilecektir.

**Otomatik durum kontrolü:** Deprem sonrasında belirlenen süre içerisinde durum bildirimi yapmayan kullanıcılara otomatik hatırlatma gönderilecektir. Yanıt alınamaması durumunda, uygun bağlantı bulunduğunda önceden belirlenen aile üyelerine ve acil durum kişilerine uyarı mesajı iletilecektir.

**Konum belirleme sistemi:** Uydu sinyalinin alınabildiği durumlarda kullanıcıların konumları internet bağlantısı olmadan belirlenebilecektir. Konum sinyali alınamadığında son bilinen konum, kayıt zamanı ve doğruluk bilgisiyle birlikte kullanılacaktır.

**Enkaz risk değerlendirmesi:** Telefon sensörlerinden elde edilen hareket bilgileri, uzun süreli hareketsizlik, bağlantı kaybı ve kullanıcı bildirimleri belirli koşullara dayanan algoritmalarla değerlendirilecektir. Bu sistem olası risk durumlarının fark edilmesine yardımcı olacaktır. Ancak kullanıcının yanıt vermemesi veya hareketsiz kalması, kesin olarak enkaz altında bulunduğu anlamına gelmeyecektir.

**Sığınak ve afet toplanma alanları:** Kullanıcılar kendilerine yakın sığınakları, afet toplanma alanlarını, hastaneleri, geçici barınma merkezlerini ve yardım dağıtım noktalarını görüntüleyebilecektir. Önceden indirilen haritalar internet bağlantısı olmadan da kullanılabilecektir. Konum bilgileri doğrulanmış kaynaklardan sağlanacaktır.

**Aile ve acil durum kişileri:** Kullanıcılar aile üyelerini ve acil durum kişilerini sisteme tanımlayabilecek, yakınlarının güvenlik durumlarını takip edebilecek ve yetkilendirme kapsamında konum bilgilerine ulaşabilecektir.

**Afet koordinasyon paneli:** Yetkili kurumlar ve arama kurtarma ekipleri için yardım taleplerinin, konum bilgilerinin ve müdahale durumlarının takip edilebileceği bir yönetim paneli oluşturulacaktır. Bu sistem gerekli kurumsal izinler ve iş birlikleri kapsamında kullanılacaktır.

**Güvenlik ve KVKK:** Uygulama, 6698 sayılı Kişisel Verilerin Korunması Kanunu dikkate alınarak geliştirilecektir. Kullanıcıların kişisel bilgileri, konumları ve mesajları şifrelenerek korunacaktır. Yalnızca gerekli veriler işlenecek, yetkisiz erişimler engellenecek ve kullanıcılar veri işleme süreçleri hakkında bilgilendirilecektir. Gerekli durumlarda açık rıza alınacaktır.

**Performans ve enerji verimliliği:** Uygulamanın yüksek performanslı, hızlı, güvenli ve düşük pil tüketimine sahip olması hedeflenecektir. Yoğun kullanım koşullarına dayanıklı bir sistem oluşturulacak, sade ve erişilebilir arayüz sayesinde kullanıcıların acil durumlarda uygulamayı kolaylıkla kullanmaları sağlanacaktır.

## 3. Hedef Kitle

Deprem Ağı uygulaması, afet sırasında iletişim ve yardım ihtiyacı bulunan bireylere ve afet yönetiminde görev alan kuruluşlara yönelik geliştirilecektir.

- Deprem riski bulunan bölgelerde yaşayan vatandaşlar.
- Afetzedeler ve enkaz altında kalan kişiler.
- Aileler ve öğrenciler.
- Yaşlı ve engelli bireyler.
- Afet gönüllüleri.
- Arama kurtarma ekipleri.
- Belediyeler ve kamu kurumları.
- Sağlık kuruluşları.
- Afet koordinasyon merkezleri.

Uygulamanın her yaş grubundan insan tarafından kolaylıkla kullanılabilmesi için sade, anlaşılır ve kullanıcı dostu bir tasarım oluşturulacaktır.

## 4. Kazanımlar ve Beklenen Faydalar

Deprem Ağı projesinin geliştirilmesiyle aşağıdaki kazanımların elde edilmesi hedeflenmektedir:

- **İnsan hayatının korunması:** Yardıma ihtiyaç duyan kişilerin daha erken fark edilmesine katkı sağlanması.
- **İletişimin sürdürülebilirliği:** İnternet ve GSM şebekeleri kesildiğinde alternatif haberleşme imkânlarının sunulması.
- **Zaman tasarrufu:** Acil yardım taleplerinin hızlı oluşturulması ve uygun bağlantı bulunduğunda ilgili alıcılara iletilmesi.
- **Ailelerin bilgilendirilmesi:** İnsanların yakınlarının güvenlik durumlarını öğrenebilmesi ve yaşanan endişenin azaltılması.
- **Arama kurtarma desteği:** Konum ve risk bilgilerinin yetkili ekiplerin çalışmalarına katkı sağlaması.
- **Güvenli alanlara erişim:** Vatandaşların sığınaklara, afet toplanma alanlarına ve yardım merkezlerine daha kolay ulaşabilmesi.
- **Kişisel verilerin korunması:** Kullanıcıların hassas bilgilerinin yetkisiz erişimlere karşı korunması.
- **Enerji tasarrufu:** Telefonların afet sırasında daha uzun süre kullanılabilmesine katkı sağlanması.
- **Afet bilincinin artırılması:** Vatandaşların afet öncesinde hazırlıklı olmalarının teşvik edilmesi.
- **Toplumsal dayanışma:** Kullanıcıların birbirlerinin yardım mesajlarını aktararak dayanışma içerisinde hareket edebilmesi.
- **Teknolojik gelişim:** Çevrimdışı haberleşme, otomatik durum kontrolü, konum belirleme ve güvenli yazılım sistemlerinin bütünleşik bir yapıda geliştirilmesi.

Sonuç olarak Deprem Ağı, afet sırasında yaşanan haberleşme sorunlarının etkilerini azaltmayı, insan hayatının korunmasına katkıda bulunmayı ve afet yönetimi süreçlerini desteklemeyi amaçlayan yenilikçi bir sosyal fayda projesidir.

Uygulama gelecekte sel, yangın ve diğer doğal afetlerde de kullanılabilecek şekilde genişletilebilir bir yapıda tasarlanacaktır. Resmî acil yardım hizmetlerinin yerine geçmek yerine bu hizmetleri destekleyen alternatif bir teknolojik çözüm olacaktır.
