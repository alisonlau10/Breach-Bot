#Breach Bot Starter Code
breachYear = 2019

#Greets user
print("Hello! I'm Breach Bot.")
userName = input("What is your name?\n")
print("Nice to meet you " + userName)

#Recounts year of breach
todaysYear = input("What year is it?\n")
timePassed = int(todaysYear) - breachYear
print("Wow! That means it has been " + str(timePassed) + " years since Facebook data breach!")

#Introduces breach
print("Would you like to learn about the Facebook data breach?")
giveInfo = input("Type 'yes' or 'no'\n")

#Explains breach
while giveInfo.lower() == "yes":
  print("What would you like to learn more about? Enter the lowercase letter of the following options: \n(a) breach details, (b) organization's response, (c) I would like to hear your reflection")
  topic = input()
  
  if topic.lower() == "a":
    print("Facebook revealed that phone numbers, full names, locations, some email addresses, and other details from user profiles from 533 million users in 106 countries were published on an amateur hacking forum. “Malicious actors” had scraped data by exploiting a vulnerability in a now-defunct feature on the platform that allowed users to find each other by phone number. ")
  
  elif topic.lower() == "b":
    print("Facebook fixed the issue in August 2019 but did not notify individual users about whether they were affected because they were not completely sure which users they had to notify. The company didn’t recommend affected users to take any actions because they said the issue wasn’t something the users could fix themselves.")
  
  elif topic.lower() == "c":
    break
  
  else:
    print("Sorry, I didn't catch that. Choose one of the options listed.")
  
  input("Press enter to continue\n")

#Introduces my take
print("\nI'm excited to share my perspective with you. Are you ready to hear my take?")
giveInfo = input("Type 'yes' or 'no'\n")

#Shares my take
while giveInfo.lower() == "yes":
  print("What would you like to learn more about? Enter the lowercase letter of the following options: \n(a) relation to the CIA Triad, (b) my reaction, (c) my advice, or (d) none")
  topic = input()

  if topic.lower() == "a":
    print("The feature that allowed users to find each other by phone number was not secure enough, allowing malicious actors to take users’ information. This was a breach of confidentiality ")

  elif topic.lower() == "b":
    print("We disagree with the organization's response because even though the issue might not be something users can fix, they should still be notified on whether their data was  stolen.")

  elif topic.lower() == "c":
    print("I would convince victims to take action by protecting their information from people who might possibly steal the information and harm them. My advice would be to remove important information about themselves from their accounts or at least make them private to others. This includes information like phone numbers, adresses, email addresses, etc..")
    
  elif topic.lower() == "d":
    break

  else:
    print("Sorry, I didn't catch that. Choose one of the options listed.")

  input("Press enter to continue\n")
#Chatbot ends conversation
print("Thanks for chatting with me, and I hope you learned something new!")