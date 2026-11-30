
# Basic Rule-Based Chatbot

# Function to generate chatbot responses
def chatbot_response(user_input):

    user_input = user_input.lower()

    if user_input == "hello" or user_input == "hi":
        return "Hi! Welcome. How can I help you?"

    elif user_input == "how are you":
        return "I'm fine, thanks! How are you?"

    elif user_input == "what is your name":
        return "My name is Python Chatbot."

    elif user_input == "what can you do":
        return "I can chat with you and answer simple questions."

    elif user_input == "thank you":
        return "You're welcome!"

    elif user_input == "good morning":
        return "Good morning! Have a nice day."

    elif user_input == "good night":
        return "Good night! Sweet dreams."

    elif user_input == "bye":
        return "Goodbye! Have a great day."

    else:
        return "Sorry, I don't understand that. Please try again."


# Main chatbot program
def start_chatbot():

    print("====================================")
    print("       WELCOME TO PYTHON CHATBOT")
    print("====================================")
    print("Type 'bye' to exit the chatbot.")

    # Loop to continue the conversation
    while True:

        user_input = input("\nYou: ")

        # Get chatbot response
        response = chatbot_response(user_input)

        print("Chatbot:", response)

        # Exit condition
        if user_input.lower() == "bye":
            break


# Start the chatbot
start_chatbot()
