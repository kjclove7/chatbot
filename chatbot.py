replies = {
    "hello": "Hello! How are you?",
    "name": "I'm your first chatbot.",
    "music": "I like the sound of clean code!",
    "food": "I don't eat, but rice sounds nice!",
}

def save(line):
    with open("chat_history.txt", "a") as file:
        file.write(line + "\n")

print("Bot: Hi! Type bye to quit.")

while True:
    message = input("You: ").lower()
    save("You: " + message)

    if "bye" in message:
        answer = "Goodbye!"
    else:
        answer = "I don't understand yet."
        for word, reply in replies.items():
            if word in message:
                answer = reply
                break

    print("Bot:", answer)
    save("Bot: " + answer)

    if "bye" in message:
        break

with open("chat_history.txt") as file:
    print("\n--- Saved chats ---")
    print(file.read())
