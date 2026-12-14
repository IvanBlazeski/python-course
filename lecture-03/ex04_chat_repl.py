HELP = "Commands: /history [n], /undo, /search <word>, /stats, /quit"


def show_history(history, arg):
    if not history:
        print("History is empty.")
        return
    if arg == "":
        n = len(history)
    elif arg.isdigit() and int(arg) > 0:
        n = int(arg)
    else:
        print("Usage: /history [n]  (n must be a positive whole number)")
        return
    shown = history[-n:]
    first_number = len(history) - len(shown) + 1
    for number, msg in enumerate(shown, start=first_number):
        print(f"{number}. {msg['role']}: {msg['content']}")


def undo(history):
    if len(history) < 2:
        print("Nothing to undo.")
        return
    history.pop()    # the bot's reply
    history.pop()    # your message
    print("Removed your last message and its reply.")


def search(history, word):
    if word == "":
        print("Usage: /search <word>")
        return
    found = False
    for number, msg in enumerate(history, start=1):
        if word.lower() in msg["content"].lower():
            print(f"{number}. {msg['role']}: {msg['content']}")
            found = True
    if not found:
        print(f"No messages contain '{word}'.")


def stats(history):
    if not history:
        print("No messages yet.")
        return
    total_length = 0
    longest = history[0]["content"]
    for msg in history:
        total_length += len(msg["content"])
        if len(msg["content"]) > len(longest):
            longest = msg["content"]
    average = total_length / len(history)
    print(f"Messages: {len(history)}")
    print(f"Average length: {average:.1f} characters")
    print(f"Longest: {longest}")


history = []
print(f"Chat started. {HELP}")

while True:
    try:
        message = input("You: ").strip()
    except (KeyboardInterrupt, EOFError):
        print()          # new line so "Goodbye" is not glued to "You:"
        break

    if message == "":
        continue

    if message.startswith("/"):
        parts = message.split(maxsplit=1)
        command = parts[0].lower()
        arg = parts[1].strip() if len(parts) > 1 else ""

        match command:
            case "/quit":
                break
            case "/history":
                show_history(history, arg)
            case "/undo":
                undo(history)
            case "/search":
                search(history, arg)
            case "/stats":
                stats(history)
            case _:
                print(f"Unknown command '{command}'. {HELP}")
        continue

    reply = f"You said: {message}"
    print(f"Bot: {reply}")
    history.append({"role": "user", "content": message})
    history.append({"role": "assistant", "content": reply})

print(f"Goodbye! {len(history)} messages in history.")