# Simple Rule-Based Chatbot

def chatbot():
    print("Chatbot: Hello! I am a simple chatbot. Type 'bye' to exit.")

    while True:
        user_input = input("You: ").lower()

        if user_input == "hello" or user_input == "hi":
            print("Chatbot: Hi! How can I help you?")

        elif user_input == "how are you":
            print("Chatbot: I'm fine, thanks! How about you?")

        elif user_input == "what is your name":
            print("Chatbot: I am a simple Python chatbot.")

        elif user_input == "bye":
            print("Chatbot: Goodbye! Have a great day!")
            break

        else:
            print("Chatbot: Sorry, I didn't understand that.")

# Run chatbot
chatbot()
