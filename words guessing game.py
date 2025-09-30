import random

print("--------------")
print("welcome to the word guessing game")
print("--------------")
n=12
words=["zallo", "hello", "window", "osumania","epsilon"]
random_words=random.choice(words)
hidden= ["_"] * len(random_words)
print(f"your word is {" ".join(hidden)}")

for k in range(1, n-1):
    print(f"you currently have {n} guesses left ")
    guess=input("enter your letter")
    for i in range(len(random_words)):
        if random_words[i]==guess and "_" in hidden:
            hidden[i]=guess
            print(" ".join(hidden))
            if "_" not in hidden:
                break
    else:
        n-=1
        print(f"there isnt {guess}")
if "_" in hidden:
    print("you have failed")
    print(f"hidden word was{random_words}")
else:
    print("congrat you have guess the hidden word ")
