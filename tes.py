print ("Belanja Makanan")
Makanan = (input ("Kamu mau beli makanan apa?: "))

Harga = (input ("Harganya berapa?: "))
if "." in Harga:
    Harga = float (Harga)
else:
    Harga = int (Harga)    
    
Jumlah =  int (input ("Berapa Jumlahnya?: "))   
total = Jumlah * Harga
print (f"Maka harga yang harus anda bayarkan sebesar: Rp.{total}")