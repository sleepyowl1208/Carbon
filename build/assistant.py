print("Hello Krishna! I am Carbon. \n")

history = []

while True:
    message = input("You: ")

    if message.lower() == "exit":
        print("Carbon, see you tomorrow!")
        break

    if message.lower() == "history":
        print("\nCarbon: Here is your conversation history \n")

        for index, item in enumerate(history, start=1):
            print(f"{index}. {item}")
        print()

    else:
        history.append(message)
        print("Carbon:",message,"\n")