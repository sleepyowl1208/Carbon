# print("Hello Krishna! I am Carbon. \n")

# history = []

# while True:
#     message = input("You: ")
#     command = message.strip().lower()

#     if command == "exit":
#         print("Carbon, see you tomorrow!")
#         break

#     elif command == "clear":
#         history.clear()
#         print(f"Carbon: Conversation history cleared.\n")

#     elif command == "count":
#         print(f"You have sent {len(history)} messages. \n")
    
#     elif command == "history":
#         if not history:
#             print("Carbon: No conversation history available. \n")
#         else:
#             print("Carbon: Here is your conversation history \n")
#             for index, item in enumerate(history, start=1):
#                 print(f"{index}. {item}")
#             print()

#     else:
#         history.append(message)
#         print("Carbon:",message,"\n")

print("Hello Krishna! I am Carbon.\n")

history = []

while True:
    message = input("You: ")
    command = message.strip().lower()

    if not command:
        continue

    if command == "exit":
        print("Carbon: See you tomorrow!")
        break

    elif command == "clear":
        history.clear()
        print("Carbon: Conversation history cleared.\n")

    elif command == "count":
        print(f"Carbon: You have sent {len(history)} messages.\n")

    elif command == "history":
        if not history:
            print("Carbon: No conversation history available.\n")
        else:
            print("Carbon: Here is your conversation history.\n")

            for index, item in enumerate(history, start=1):
                print(f"{index}. {item}")

            print()

    else:
        history.append(message)
        print("Carbon:", message, "\n")