def say_hello(second_name):
    print("Hallo, Herr" + " " + second_name + "!")

def insult(bad_word):
    print("In meinen Augen sind sie einfach nur ein " + bad_word + ".")

say_hello("Müller")
insult("Schlabbeflicker")
print("")

counter = 1

print("Und jetzt schreibe ich zur Strafe 5x den gleichen Satz...")
while counter <=5:
    print(str(counter) + ".")
    say_hello("Wagner")
    insult("Depperle")
    counter = counter + 1
print("")
print("Das war's, tschüss!")