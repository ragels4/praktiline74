from Moodul import *
nimi = ""
email = ""
while True:
    valik = input("Kas te soovite kirjuta test? (y/n)")
    if valik.lower() == "y":
        nimi = input("Sisesta oma nimi: ")
        check = checktest(nimi)
        if check == True:
            print("Te olete juba testi teinud.")
            break
        else:
            mail = input("Sisesta teie email formatis (email@mail.ee): ")
            email = mail
            result = kusimustik()
            emaili_saatmine_kasutajale(nimi, email, result)
            print("Tulemus on saadetud teile!")
    elif valik.lower() == "n":
        while True:
            valik2 = input("Kas sa tahad lisa küsimus? (y/n): ")
            if valik2.lower() == "y":
                lisa_kusimus()
                continue
            elif valik2.lower() == "n":
                print("Head aega!")
                break
            else: 
                print("Vale valik, proovi uuesti. (y/n)")
                continue
        break
    else:
        print("Vale valik, proovi uuesti. (y/n)")
        continue
