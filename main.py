from app.chatbot import DentalChatbot


bot = DentalChatbot()

while True:

    user_input = input("\nSen: ")

    if user_input.lower() in [
        "çık",
        "exit",
        "quit"
    ]:

        print("Bot: Görüşmek üzere.")
        break

    answer = bot.ask(user_input)

    print(f"\nBot: {answer}")



