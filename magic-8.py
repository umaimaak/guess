import random
num = random.randint(0,10)
print("ask a yes or no question ")
q=input("question:  ")
print("Magic 8 Ball:  ")
if num == 1:
  print("Yes - definetly.")
elif num == 2:
  print("It is decidely so.")
elif num == 3:
  print("Without a doubt.")
elif num == 4:
  print ("Reply hazy, try again.")
elif num == 5:
  print ("Ask again later.")
elif num == 6:
  print ("Better not tell you now.")
elif num == 7:
  print ("My source says no.")
elif num == 8:
  print ("Outlook not so good.")
else :
  print("Very doubtful.")


