
print("Welcome to Harshal's Python Chatbot!")
print("Type 'exit' to stop the chatbot.")

while True:
    user_input = input("You: ").lower().strip()

    if user_input == "exit":
        print("Chatbot: Goodbye! Have a nice day.")
        break
    elif "hello" in user_input or "hi" in user_input:
        print("Chatbot: Hello! How can I help you?")
    elif "name" in user_input:
        print("Chatbot: I am a Python chatbot.")
    elif "help" in user_input:
        print("Chatbot: I can answer simple questions.")
    else:
        print("Chatbot: Sorry, I don't understand that yet.")
