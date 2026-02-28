# 📰 Haber Bot Programı

Haber Bot Programı, Python kullanılarak geliştirilmiş modern ve kullanıcı dostu bir masaüstü RSS haber okuyucu uygulamasıdır. Güncel haberleri çeşitli kategoriler altında, farklı popüler haber sitelerinden çeker ve tek bir şık arayüz üzerinden okumanıza imkan tanır. 

---

## ✨ Özellikler
* **Kategori Bazlı Seçim:** Sol taraftaki menüyü kullanarak tek tıkla 4 ana başlığa erişim:
  * 🔥 Son Dakika
  * 🌍 Dünya
  * 💰 Ekonomi
  * ⚕️ Sağlık
* **Otomatik Yükleme:** Uygulama açıldığında varsayılan olarak "Son Dakika" haberleri ana ekranda hazır şekilde gelir.
* **Varsayılan Tarayıcı Desteği:** İlgilendiğiniz haberin linkine tıkladığınızda haberin içeriği varsayılan sistem tarayıcısında sorunsuzca görüntülenir.
* **Çoklu Kaynak:** Haberler hem "Ensonhaber" hem de "CNN Türk" RSS sistemlerinden entegre edilir.

---

## 🛠️ Kullanılan Teknolojiler ve Kütüphaneler

Projenin geliştirilmesinde aşağıdaki araçlar ve Python kütüphaneleri kullanılmıştır:

* **Python 3.x:** Projenin ana dili.
* **Tkinter & ttk:** Uygulamanın modern ve interaktif grafiksel kullanıcı arayüzü (GUI) için kullanıldı. 
* **feedparser:** İnternet üzerindeki RSS bağlantılarını (XML) çözümleyip haber verilerini (başlık, link) sadeleştirmek amacıyla kullanıldı.
* **webbrowser:** Haber linkinin varsayılan web tarayıcısında hızlıca ve dışarıdan açılmasını sağlamak amacıyla kullanıldı.

---

## ⚙️ Kurulum ve Çalıştırma

### Gereksinimler
Projeyi kendi bilgisayarınızda sorunsuzca çalıştırabilmek için `feedparser` kütüphanesinin yüklü olması gerekir.

1. **Python Kurulumu:** Bilgisayarınızda Python yüklü değilse, [python.org](https://www.python.org/downloads/) adresinden indirip yükleyin.
2. **Kütüphane Kurulumu:** Terminal(CMD) ekranını açın ve aşağıdaki komudu çalıştırarak eksik eklentiyi yükleyin:
   ```bash
   pip install feedparser
   ```
3. **Uygulamayı Çalıştırma:** İlgili kütüphane yüklendikten sonra komut satırından ya da kullandığınız bir kod editörü (VScode vb.) üzerinden `haber_bot.py` dosyasını çalıştırabilirsiniz:
   ```bash
   python haber_bot.py
   ```

---

## 📝 Kullanım Talimatları

1. Uygulamayı çalıştırdığınızda sizi sol tarafta menü ve sağ tarafta ana okuma alanı karşılar. 
2. Sol menüden ilgilendiğiniz kategori butonuna (Örneğin: *Ekonomi*) tıklayın.
3. Sağ ekranda seçtiğiniz habere ait başlıklardan ve yayıncı platform bilgisinden oluşan haber kartları listelenecektir.
4. Altı çizili mavi linke tıklayarak haberin tüm detayını varsayılan (Chrome, Edge vs.) tarayıcınızda açıp kolaylıkla okuyabilirsiniz.

---
