def chatbot_msgg():
    while True:
        msgg = input("YOU: \n")
        message=msgg.lower().strip()
        if message in ("hi","hello","hy"):
            print("CHATBOT: \nHello!")
        elif("how are you" in message):
            print("CHATBOT: \nI am good, thank you for asking")
        elif ("bye" in message or "goodbye" in message):
            print("CHATBOT: \nGoodbye have a great day")
            break
        else:
            print("CHATBOT: \nSorry, I don't understand")

chatbot_msgg()