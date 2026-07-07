print("🤖 Welcome to EC Learnix Chatbot")
print("Type 'exit' to stop the chatbot.")

while True:
    user = input("\nYou: ").lower()

    if user == "hello":
        print("Bot: Hello! Welcome to EC Learnix.")

    elif user == "hi":
        print("Bot: Hi! How can I help you?")

    elif user == "course":
        print("Bot: We offer Python, Java, Cloud Computing and AI courses.")

    elif user == "internship":
        print("Bot: We provide internship programs with certificates.")

    elif user == "bye":
        print("Bot: Goodbye! Have a nice day.")
        break

    elif user == "exit":
        print("Bot: Chat ended.")
        break

    else:
        print("Bot: Sorry, I didn't understand. Please try again.")