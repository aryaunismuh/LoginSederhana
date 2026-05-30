# auth.py

from hashing import hash_md5, hash_sha256
from database import load_data, save_data


def registrasi():

    data = load_data()

    print("\n===== REGISTRASI =====")

    username = input("Username : ").strip()

    if not username:
        print("Username tidak boleh kosong!")
        return

    for user in data["users"]:
        if user["username"].lower() == username.lower():
            print("Username sudah digunakan!")
            return

    password = input("Password : ").strip()

    if not password:
        print("Password tidak boleh kosong!")
        return

    print("\nPilih Algoritma")
    print("1. MD5")
    print("2. SHA-256")

    pilihan = input("Pilihan : ")

    if pilihan == "1":
        algoritma = "MD5"
        password_hash = hash_md5(password)

    elif pilihan == "2":
        algoritma = "SHA-256"
        password_hash = hash_sha256(password)

    else:
        print("Pilihan tidak valid!")
        return

    data["users"].append({
        "username": username,
        "algorithm": algoritma,
        "password_hash": password_hash
    })

    save_data(data)

    print("\n===== DATA REGISTRASI =====")
    print("Username      :", username)
    print("Password Asli :", password)
    print("Algoritma     :", algoritma)

    print("\nHasil Hash :")
    print(password_hash)

    print("\nRegistrasi Berhasil!")


def login():

    data = load_data()

    print("\n===== LOGIN =====")

    username = input("Username : ")
    password = input("Password : ")

    for user in data["users"]:

        if user["username"] == username:

            if user["algorithm"] == "MD5":
                input_hash = hash_md5(password)
            else:
                input_hash = hash_sha256(password)

            print("\nPassword Input :")
            print(input_hash)

            print("\nPassword Database :")
            print(user["password_hash"])

            print("\nStatus :")

            if input_hash == user["password_hash"]:
                print("LOGIN BERHASIL")
            else:
                print("LOGIN GAGAL")

            return

    print("Username tidak ditemukan!")


def lihat_user():

    data = load_data()

    print("\n===== DATA USER =====")

    if len(data["users"]) == 0:
        print("Belum ada data.")
        return

    for i, user in enumerate(data["users"], start=1):

        print(f"\nUser {i}")
        print("Username      :", user["username"])
        print("Algoritma     :", user["algorithm"])
        print("Password Hash :", user["password_hash"])