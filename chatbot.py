
print("Welcome to Basic Chatbot!")
print("You can chat with me.")
print("Type 'bye' to exit the chatbot.")

while True:
    user = input("\nYou: ").lower()

    if user == "hello":
        print("Bot: Hi!")

    elif user == "how are you":
        print("Bot: I'm fine, thanks!")

    elif user == "bye":
        print("Bot: Goodbye!")
        break

    else:
        print("Bot: Sorry, I don't understand.")
