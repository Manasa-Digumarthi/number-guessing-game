import random
print("🎯WELCOME TO THE GUESSING GAME!")
print("\"Rules and Hints:-\"")
print("I'm thinking of a number between 1 and 100")
print("You try to guess the number.")
print("1️⃣ If your guess is less than 1 0r more than 100 -> OUT OF BOUNDS.")
print("On your first guess:")
print("2️⃣ If you are close(within 10)-> You're close to my number!")
print("3️⃣ If you are far(more than 10 away) -> You're far away! Try a different number")
print("On later guesses:")
print("4️⃣ If you are closer than before guess -> Yes! you're getting closer")
print("5️⃣ If you are farther than before guess -> You're moving away from my number!")
print("6️⃣ Guess the number exactly -> Winning message with nummber of guesses an the secret nummber")
print("Can you guess it? Let's find out! 😄")
secret_number=random.randint(1,100)
guesses=[0]
while True:
    guess= int(input("👉 Enter your guess: "))

    if guess< 1 or guess > 100:
        print("🚫 Oops! That's outside the range (1-100). Try again!")
        continue
    if guesses[-1]==0:
        if abs(secret_number - guess) <=10:
            print("🔥 You're close to my number!")
        else:
            print("You're far away! Try a different number")
    else:
        if abs(secret_number-guess) < abs(secret_number - guesses[-1]):
            print("🔥🔥 Yes! you're getting closer")
        else:
            print("You're moving away from my number!")
    guesses.append(guess)
    if guess == secret_number:
        print(f"🎉 Boom! You nailed it, you guessed {secret_number} in {len(guesses)-1} tries!")
        break