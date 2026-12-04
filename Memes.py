meme_dict = {
            "CRINGE": "Sesuatu yang sangat aneh atau memalukan",
            "LOL": "Tanggapan umum terhadap sesuatu yang lucu",
            "XD" : "Muka ketawa dengan mata tutup",
            "UNO REVERSE":"Kartu yang berasal dari uno dan mengantikan arah",
            "SHEESH":"sedikit ketidaksetujuan"
    
            }

for i in range(5):
    word = input("Ketik kata yang tidak Kamu mengerti (gunakan huruf kapitalsemua!):")
    if word in meme_dict.keys():
        print("Ketemu:" + word)
    
 
    else:
        print(" Tidak ketemu!")
   
  
