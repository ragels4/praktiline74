loend=[]
kus_vas={}  

def andmete_lugemine_failidest():

    pass


def andmete_salvestamine_failidesse():

    pass
   
def testimine():

    pass



import os
import glob

def loe_faililst(failinimi:str)->list:    
    with open(failinimi, "r", encoding="utf-8") as f:
            for rida in f:
                loend.append(rida.strip())

    for rida in loend:
        kysimus, vastus = rida.split(":")
        kus_vas[kysimus.strip()] = vastus.strip()




import smtplib, ssl 
from email.message import EmailMessage

def emaili_saatmine():
    kellele=input("Sisesta kellele saata: ")
    kellelt=input("Sisesta kellelt saata: ")
    kiri="Tere, see on testkiri!"
    smtp_server="smtp.gmail.com"
    port=587
    password="sqmq vlwg lvkg lhhg"
    message=EmailMessage()
    message.set_content(kiri)
    message["Subject"]="Testkiri"
    message["From"]="Dominik Ragel"
    message["to"]=kellele
    context=ssl.create_default_context()
    try:
        with smtplib.SMTP(smtp_server,port) as server:
            server.starttls(context=context)
            server.login(kellelt,password)
            server.send_message(message)
            print("Kiri saadetud edukalt")
    except Exception as e:
        print(f"Midagi läks valesti ...{e}")