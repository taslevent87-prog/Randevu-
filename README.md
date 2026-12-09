# Python ile Randevu Takip Sistemi

## Projenin amacı
Bu proje, bir sağlıklı yaşam kompleksi için terminal üzerinden çalışan randevu ve gelir/kâr takip programıdır.

## Özellikler
- Randevu ekleme, listeleme ve müşteri adına göre arama
- Bekleyen randevuyu iptal etme veya tamamlandı olarak işaretleme
- Aynı tarih ve saatte iki aktif (Bekliyor) randevu oluşturulmasını engelleme
- Randevuları `randevular.json` dosyasında saklama; program yeniden açıldığında yükleme
- Tamamlanan hizmetler için toplam gelir, maliyet, kâr, kâr yüzdesi ve NumPy ile ortalama ücret hesaplama
- Pandas ile hizmet türlerine göre tamamlanan randevu sayısı, gelir ve kâr raporu

## Kullanılan hizmetler ve ücretler
| Hizmet | Ücret | Tahmini maliyet |
|---|---:|---:|
| Masaj | 1.000 TL | 400 TL |
| Cilt Bakımı | 800 TL | 300 TL |
| Yoga | 500 TL | 150 TL |
| Pilates | 600 TL | 200 TL |
| Fizyoterapi | 1.200 TL | 600 TL |

Kâr = Ücret - Tahmini maliyet olarak hesaplanır. Kâr yüzdesi = Toplam kâr / Toplam gelir x 100 formülüyle bulunur. Maliyetler örnek çalışma için belirlenmiştir.

## Kurulum ve çalıştırma
1. Bilgisayarınızda Python 3 kurulu olmalıdır.
2. Bu klasörü bilgisayarınıza çıkarın.
3. Terminali / Komut İstemi'ni bu klasörde açın.
4. Gerekli kütüphaneleri yükleyin:

   ```bash
   python -m pip install -r requirements.txt
   ```

5. Programı başlatın:

   ```bash
   python main.py
   ```

Windows'ta `python` komutu çalışmazsa `py main.py` komutunu deneyebilirsiniz.

## Kullanım
Menüden yapmak istediğiniz işlemin numarasını girin. Randevu tarihi `GG.AA.YYYY`, saat ise 24 saat biçiminde `SS:DD` olarak girilmelidir. Randevu numarası, listeleme ekranında görünür. İptal ve tamamlama işlemleri bu numarayla yapılır.

## Örnek veriler
`randevular.json` dosyasında 20 adet örnek randevu bulunmaktadır. Program ilk açıldığında bu kayıtları otomatik yükler. Kendi kayıtlarınızı ekledikçe aynı dosya güncellenir.

## Dosyalar
- `main.py`: Programın Python kaynak kodu
- `randevular.json`: Örnek ve sonradan kaydedilen randevular
- `requirements.txt`: Gerekli Python kütüphaneleri

## GitHub teslimi
Projeyi kendi GitHub hesabınıza yükleyin. Ödev koşulu gereği en az 5 anlamlı commit oluşturun. Örneğin:
1. `Proje klasörü ve README eklendi`
2. `Randevu sınıfı ve JSON işlemleri eklendi`
3. `Randevu ekleme ve listeleme özellikleri eklendi`
4. `Arama, iptal ve tamamlama işlemleri eklendi`
5. `NumPy ve Pandas gelir raporu eklendi`

Commit mesajları gerçekten yaptığınız değişiklikleri yansıtmalıdır. GitHub bağlantınızı teslim belgesine ekleyin.
