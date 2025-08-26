import random
word = ["python","programming","tech","languages"]
w = random.choice(word)
guessedWord = ['_'] * len(w)
attempts = 6
while attempts > 0:
  print('\nCurrent word: ' + ' '.join(guessedWord))

  guess = input('Guess a letter: ').lower()
   
  if guess in w:
    for i in range(len(w)):
        if w[i] == guess:
            guessedWord[i] = guess

        
  else:
    attempts -= 1
    print('Wrong guess! Attempts left: ' + str(attempts))
  if '_' not in guessedWord:
    print('\nCongratulations!! You guessed the word: ' + w)
    break

if attempts == 0 and '_' in guessedWord:
  print('\nYou\'ve run out of attempts! The word was: ' + w)