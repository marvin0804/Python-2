
todos = []

for _ in range(10000000):
    print("Was möchten Sie tun?")
    print("(1) To-dos anzeigen")
    print("(2) To-dos hinzufügen")
    print("(F) Programm beenden")

    option = input("Bitte auswählen: ")

   
    if option.lower() == "f":
        break

    if option.isdigit():  
        if int(option) == 1:
            print("Meine Liste hat diese Elemente:")
            for todo in todos:
                print(f"- {todo}")

        elif int(option) == 2:
            newitem = input("Was möchten Sie hinzufügen? ")
            todos.append(newitem)

    print("")  

print("Programm beendet.")

