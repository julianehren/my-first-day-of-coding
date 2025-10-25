print("Willkommen auf Tabak.com!")
print("")

age = int(input("Bitte geben Sie ihr Alter ein: "))
day_of_month = int(input("Bitte geben Sie den aktuellen Tag des Monats ein: "))
current_month = int(input('Bitte geben Sie den aktuellen Monat in Zahlenform ein (z.B. "9" für September): '))

if age < 18 and (day_of_month == 6 and current_month == 9):
    print("Heute ist dein Glückstag und du darfst reinkommen obwohl du noch nicht volljährig bist!")
    print("Willkommen auf Tabak.com!")

elif age < 18:
    print("Zugriff verweigert! Zur Nutzung dieses Programm musst du volljährig sein!")
    print("Have a nice day!")

elif age == 69:
    print("Nice...")
    print("Willkommen auf Tabak.com!")

else:
    print("Willkommen auf Tabak.com!")