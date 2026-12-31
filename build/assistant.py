print("Hello Krishna! I am Carbon. \n")

history = []

while True:
    message = input("You: ")

    if message.lower() == "exit":
        print("Carbon, see you tomorrow!")
        break

    if message.lower() == "history":
        print("\nCarbon: Here is your conversation history \n")
        for item in history:
            print(item)
        print()
    else:
        history.append(message)
        print("Carbon:",message,"\n")