import json

replies = {
    "hello": "Hello! How are you?",
    "name": "I'm your first chatbot.",
    "music": "I like the sound of clean code!",
    "food": "I don't eat, but rice sounds nice!",
}

try:
    with open("replies.json") as file:
        replies.update(json.load(file))
except FileNotFoundError:
    pass

def save(line):
    with open("chat_history.txt", "a") as file:
        file.write(line + "\n")

print("Bot: Hi! Type bye to quit.")

while True:
    message = input("You: ").lower().strip(" !?.,")
    save("You: " + message)

    if "bye" in message:
        print("Bot: Goodbye!")
        save("Bot: Goodbye!")
        break

    for word, reply in replies.items():
        if word in message:
            print("Bot:", reply)
            save("Bot: " + reply)
            break
    else:
        new = input("Bot: What should I say? ")
        if message and new:
            replies[message] = new
            with open("replies.json", "w") as file:
                json.dump(replies, file)
            print("Bot: Thanks, I learned it!")
