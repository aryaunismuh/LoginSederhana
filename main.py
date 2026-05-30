# main.py

from auth import registrasi, login, lihat_user


def menu():

    while True:

        print("\n=================================")
        print(" SISTEM LOGIN SEDERHANA ")
        print("=================================")
        print("1. Registrasi")
        print("2. Login")
        print("3. Lihat Data User")
        print("4. Keluar")

        pilihan = input("Pilih Menu : ")

        if pilihan == "1":
            registrasi()

        elif pilihan == "2":
            login()

        elif pilihan == "3":
            lihat_user()

        elif pilihan == "4":
            print("Program selesai.")
            break

        else:
            print("Menu tidak tersedia!")


if __name__ == "__main__":
    menu()