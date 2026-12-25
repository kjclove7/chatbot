replies = {
    "hello": "Hello! How are you?",
    "name": "I'm your first chatbot.",
    "music": "I like the sound of clean code!",    "food": "I don't eat, but rice sounds nice!",
    
}

print("Bot: Hi! Type bye to quit.")

while True:
    message = input("You: ").lower()

    if "bye" in message:
        print("Bot: Goodbye!")
        break

    for word, reply in replies.items():
        if word in message:
            print("Bot:", reply)
            break
    else:
        print("Bot: I don't understand yet.")
