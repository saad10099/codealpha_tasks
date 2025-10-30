def chatbot(input_of_user):
    if input_of_user == "hello":
        return "hi"
    elif input_of_user == "how are you":
        return "I am fine,thanks!"
    elif input_of_user == "by":
        return "Goodbye!"
    else:
        return "Sorry, I don't understand."

start = True

while start:
    user_input = str(input("Start Chat : ")).lower()
    reply = chatbot(user_input)
    print("Reply : ",reply)
    if reply == "Goodbye!":
        start = False

