import random
password_dict = ["+-/*!&$#?=@abcdefghijklnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890"]

password_dict2 = ["abc239817", "def982176", "ghi1982763" ,"jkl564532", "mno109287436"]

pilihan = input('Tolong pilih: apakah ingin bikin password sendiri(1) atau acak(2)?')

if pilihan == "1":
    kode = input("Masukan kode yang kamu inginkan:")
    print('Passwordmu:', kode)


elif pilihan == "2":
    enter = input("silakan pencet (3) untuk acakan")
    if enter == "3":
                  print(random.choice(password_dict2))

         
