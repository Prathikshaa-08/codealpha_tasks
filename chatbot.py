
def chatbot():
    print("Hello! I am a simple chatbot.")
    print("You can talk to me. Type 'bye' to exit.")

    while True:
        user_input = input("You: ").lower().strip().rstrip("?")

        if user_input == "hello" or user_input == "hi":
            print("ChatBot: Hi! How are you?")

        elif user_input == "how are you":
            print("ChatBot: I'm fine, thanks!")

        elif user_input == "i am good":
            print("ChatBot: That's nice to hear!")

        elif user_input == "what can you do":
            print("ChatBot: I can have a simple conversation with you.")

        elif user_input == "i am bored":
            print("ChatBot: You should try listening to music!")

        elif user_input == "tell me a joke":
            print("ChatBot: Why did the computer get cold? It left its Windows open!")

        elif user_input == "tell me a fact":
            print("ChatBot: Octopuses have three hearts!")

        elif user_input == "thank you":
            print("ChatBot: You're welcome!")

        elif user_input == "bye":
            print("ChatBot: Goodbye!")
            break

        else:
            print("ChatBot: Sorry, I don't understand that.")

chatbot()


