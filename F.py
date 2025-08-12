absender = input("Wer ist der Absender? ")

print(" ")

def generate-news(name, absender):
    name = input("Wie ist dein Name? ")
    print(f"Guten Tag, {name}")
    print(" ")
    print("hiermit informiere ich Sie, dass sich meine Anschrift geändert hat. Bitte verwenden Sie ab sofort folgende Adresse:")
    print("Windowsstraße 69")
    print(" ")
    print("Mit Freundlichen Grüßen")
    print(f"{absender}")


generate-news(absender)
generate-news(absender)
generate-news(absender)
generate-news(absender)

