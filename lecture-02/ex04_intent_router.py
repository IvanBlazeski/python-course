from datetime import datetime
message = input("You: ")
low = message.lower()
clean = "".join(c for c in low if c.isalnum() or c.isspace())
words = clean.split()

intents = {
    "greeting": ["hi", "hello", "hey", "здраво", "ѕдраво", "zdravo"],
    "farewell": ["bye", "goodbye", "чао", "пријатно", "ciao"],
    "time":     ["time", "clock", "hour", "час", "часот"],
    "weather":  ["weather", "temperature", "rain", "време", "времето", "температура"],
    "help":     ["help", "assist", "помош", "помогни"],
}
# "време" is only in weather: in Macedonian it usually means weather,
# and having it in both lists would always cause a tie.

counts = {}
for intent, keywords in intents.items():
    count = 0
    for w in words:
        if w in keywords:
            count += 1
    counts[intent] = count

best = max(counts.values())         
winners = []
for name, count in counts.items():
    if count == best:
        winners.append(name)        
if best == 0 or len(winners) > 1:
    intent = "unknown"              
else:
    intent = winners[0]       

color = "red"

print(f"Intent: {intent}")

match intent:
    case "greeting":
        reply = "Hello! How can I help?"
    case "farewell":
        reply = "Goodbye! Have a nice day."
    case "time":
        reply = f"It's {datetime.now().strftime('%H:%M')}."
    case "weather":
        reply = "I can't check the weather yet."
    case "help":
        reply = "I can greet you, tell the time or talk about the weather."
    case _:
        reply = "Sorry, I didn't understand."

print(f"Bot: {reply}")     

print(f"Intent: {intent}")

# Tests (message - intent):
#  1. "Hello!"               - greeting
#  2. "Здраво"               - greeting   (Macedonian keyword)
#  3. "Bye bye"              - farewell   (2 matches)
#  4. "Чао"                  - farewell
#  5. "What time is it?"     - time
#  6. "Какво е времето?"     - weather    ("времето" is a weather keyword)
#  7. "Will it rain?"        - weather
#  8. "Help"                 - help
#  9. "Hi, what time is it?" - unknown    (tie: greeting 1, time 1)
# 10. "banana"               - unknown    (0 matches)
# 11. "HELLO!!!"             - greeting   (case and punctuation ignored)
# 12. "Колку е часот?"       - time