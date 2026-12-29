import random
from colorama import Fore, init

while True:

    init(autoreset=True)

    frukter = ["Äpple", "Banan", "Päron", "Kiwi", "Apelsin", "Melon"]
    valdFrukt = random.choice(frukter).lower()
    fråga = input("Det har valts en slumpmässig frukt mellan frukterna, äpple, banan, päron, kiwi, apelsin, och melon. Gissa den slumpmässiga frukten: ").lower().strip()

    if fråga == valdFrukt:
        print(Fore.GREEN + "Grattis!", "Du valde rätt, det var " + valdFrukt)

    else:
        print(Fore.RED + "Fel.")

    avslutningsfråga = input("Vill du sluta? ja/nej: ")
    if avslutningsfråga.lower().strip() == "nej":
        continue
    else:
        break