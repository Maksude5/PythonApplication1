# Kullanýcý Bilgileri
name = input("Enter your name: ")
age = int(input("Enter your age: "))
height = float(input("Enter your height: "))
print("Your name is", name)
print("Your age is", age)
print("Your height is", height)

# Ders Notlarý Ortalamasý
mat = 90
fizik = 80
kimya = 56
ort = (mat + fizik + kimya) / 3
print("Ortalama:", ort)

# String Ýþlemleri
my_string = "python baslangic ödevi"
print(my_string[0])  # Ýlk harf
print(my_string[-1])  # Son harf
print(len(my_string))  # Uzunluk
print(my_string[::-1])  # Ters çevirme

# Matematiksel Ýþlemler
print("Ýki sayý giriniz:")
x = int(input())
y = int(input())
print("Çarpma:", x * y)
print("Bölme:", x / y)
print("Toplama:", x + y)
print("Çýkarma:", x - y)
print("Mod:", x % y)
print("Kuvvet:", x ** y)

# Geçme Durumu
ort = 60
if ort >= 50:
    print("Geçti")
else:
    print("Kaldý")

# Yaþ Kontrolü
age = int(input("Kaç yaþýndasýnýz?: "))
if age >= 18:
    print("Ehliyet alabilirsiniz")
else:
    print("Ehliyet alamazsýnýz")

# Ýndirim Hesaplama
fiyat = float(input("Ürünün fiyatý: "))
indirim_orani = float(input("Ýndirim oraný (yüzde): "))
etiket_fiyati = fiyat - (fiyat * indirim_orani / 100)
print("Etiket fiyatý:", etiket_fiyati)

# Mantýksal Operatörler
x = 10
y = 20
z = 30
print(x < y and z > y)
print(x < y or y > z)
print(not x == y)

# Ürün Fiyatlarý ve Ýndirim
print("3 ürünün fiyatlarýný giriniz:")
x = float(input())
y = float(input())
z = float(input())
toplam = x + y + z
if toplam >= 200:
    print("Ödenecek tutar:", toplam - (toplam * 10 / 100))
else:
    print("Ödenecek tutar:", toplam)

# Yaþ Kategorisi
dogum_yili = int(input("Doðum yýlýnýzý giriniz: "))
yas = 2025 - dogum_yili
if yas <= 12:
    print("Çocuksunuz")
elif yas < 18:
    print("Ergensiniz")
else:
    print("Yetiþkinsiniz")