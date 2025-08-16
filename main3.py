import random
from libs import welcome_message


welcome_message("SELAMAT DATANG DI CUYPY GAMES")

nama_user=input("masukkan nama kamu:")

while nama_user == "":
    nama_user=input("nama harus di isi:")




while True:
    cuypy_position=random.randint(1,4)
    bentuk_goa="|_|"
    goa_kosong=[bentuk_goa] * 4
    goa=goa_kosong.copy()
    goa[cuypy_position-1]="|o_o|"
    goa=''.join(goa)
    goa_kosong=''.join(goa_kosong)

    print(f'''
      Halo {nama_user} perhatikan goa di bawah ini
      {goa_kosong}
      ''')

    pilihan_user=int(input("menurut kamu cuypy berada di goa berapa?[1,2,3,4]:"))

    confirm=input(f"apakah kamu yakin mengkonfirmasi jawaban anda adalah {pilihan_user}?[y/n]:")


    if confirm == "y":
     if pilihan_user == cuypy_position:
        print(f"kamu benar posisi cuypy ada di {cuypy_position}")
        print(f"{goa}")
     else:
        print(f"kamu salah,posisi cuypy ada di {cuypy_position} dan kamu meilih {pilihan_user}")
        print(f"{goa}")
    elif confirm == "n":
        print("silahkan mengulang")
        exit()
    else:
        print("input yang di masukkan tidak valid")
        exit()

    play_again = input("apakah kamu ingin melanjutkan?[y/n]")
    if play_again == "n":
        break
    
print("game selesai")
        