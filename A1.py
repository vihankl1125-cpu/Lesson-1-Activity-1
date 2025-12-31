print("Hello I am AI bot! What's your name?")
name = input()

print("Nice to meet you", name)

print("How are you feeling today? (good/bad)")
mood = input().lower()

if mood == "good":
    print("I am glad to hear that!")
elif mood == "bad":
    print("I am sorry to hear that — I hope things get better soon.")
else:
    print("I see — sometimes it's hard to put feelings into words.")

print("What is your favourite sport?")
sport = input()

print("WOW! That sounds like a fun game!")

print("I hope you enjoyed the session. Please give your feedback (1 through 5).")
feedback = input()
print("Thank you for", feedback)
print("It was nice chatting with you", name, "goodbye")
