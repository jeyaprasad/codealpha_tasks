def get_chatbot_response(user_input):
    """
    Function to handle the logic and return predefined replies 
    based on the user's input using if-elif statements.
    """
    # Convert to lowercase and strip whitespaces to handle variations like "Hello " or "BYE"
    user_input = user_input.lower().strip()
    
    if "hello" in user_input:
        return "Hi!"
    elif "how are you" in user_input:
        return "I'm fine, thanks!"
    elif "bye" in user_input:
        return "Goodbye!"
    else:
        return "I'm not sure how to answer that. Try saying 'hello', 'how are you', or 'bye'."


def start_chatbot():
    """
    Function to run the main chat loop (Input/Output).
    """
    print("Chatbot: Hello! I'm your assistant. Type something to start chatting (or 'bye' to exit).")
    
    # Loop to keep the conversation going
    while True:
        # Input from the user
        user_message = input("You: ")
        
        # Get the predefined reply from our function
        bot_reply = get_chatbot_response(user_message)
        
        # Output the chatbot's response
        print(f"Chatbot: {bot_reply}")
        
        # Break the loop and stop the program if the user says "bye"
        if "bye" in user_message.lower():
            break

# Run the chatbot application
if __name__ == "__main__":
    start_chatbot()