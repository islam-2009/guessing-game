secretWord = "Islam"
guessWord = ""
guessLimit = 5
guessCount = 0
out_of_guesses=False
print(f"All attempts are equal {guessLimit}")
while guessWord!=secretWord and not out_of_guesses:
    if guessCount < guessLimit:
        guessWord = input(f"Enter Word {guessCount + 1} : ")
        guessCount+=1
    else:
        out_of_guesses = True

if out_of_guesses:
    print("You Lose")
else:
    print("You Win")








