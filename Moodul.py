import smtplib, ssl
import random
from email.message import EmailMessage

kus = []
vas = []

nimi = ""

with open("kusimused.txt", "r", encoding="utf-8") as f:
    for rida in f:
        kus.append(rida.strip())
with open("vastused.txt", "r", encoding="utf-8") as f:
    for rida in f:
        vas.append(rida.strip())

def checktest(nimi:str):
    with open("koik.txt", "r", encoding="utf-8") as f:
        for rida in f:
            if nimi in rida:
                return True
    return False

def emaili_saatmine_kasutajale(nimi, email, result):
    kellele=email
    kellelt="dominikragel239@gmail.com"
    kiri=f"""Tere {nimi}!
    Teie testi tulemus on: {result}
    """
    smtp_server="smtp.gmail.com"
    port=587 #465
    password="sqmq vlwg lvkg lhhg"
    message=EmailMessage()
    message.set_content(kiri)
    message["Subject"]="Test"
    message["From"]="Vins Dominiks Ragels"
    message["To"]=kellele
    context=ssl.create_default_context()

    try:
        with smtplib.SMTP(smtp_server,port) as server:
            server.starttls(context=context)
            server.login(kellelt,password)
            server.send_message(message)
            print("Kiri saadetud edukalt!")
    except Exception as e:
        print(f"Midagi läks valesti ...{e}")


def kusimustik():
    punktid = 0
    kusimus = 0
    kusiamount = random.randint(1, len(kus)-1)
    for i in range(kusiamount):
        kusamount = random.randint(0, len(kus)-1)
        print(kus[kusamount])
        answer = input("Vasta: ").lower()
        answer = answer.strip()
        if answer == vas[kusamount]:
            print("Õige vastus!")
            punktid += 1
        else:
            print("Vale vastus!")
    print(f"Teie punktid: {punktid}/{kusiamount}")
    result = ""
    if (punktid / kusiamount) * 100 >= 50:
        result = f"{punktid}/{kusiamount}"
    else:
        result = f"{punktid}/{kusiamount}"
        

    return result



def lisa_kusimus():
    while True:
        uus_kusimus = input("Sisesta uus küsimus: ")
        uus_vastus = input("Sisesta õige vastus: ")
        valiks = input(f"Kas kõik on õige? Küsimus: {uus_kusimus}, Vastus: {uus_vastus} (y/n): ")
        if valiks.lower() == "y":
            with open("kusimused.txt", "a", encoding="utf-8") as f:
                f.write("\n" + uus_kusimus)
            with open("vastused.txt", "a", encoding="utf-8") as f:
                f.write("\n" + uus_vastus)
            print("Küsimus ja vastus lisatud.")
            break
        elif valiks.lower() == "n":
            continue
        else:
            print("Vale valik, proovi uuesti. (y/n)")
            break



