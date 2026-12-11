print("Anybody there?")
name = "Unknown"

while True:
    chat = input("You: ").lower()

    if chat == "yes":
        print("Hey...")
    elif chat == "how are you?":
        print("I am good, how are you?")
    elif chat == "whats your name?":
        if name == "Unknown":
            print("What name will you give me? ")
            name = input("Name: ")
            print ("I like that name " + name + "!" " Whats yours?")
            yourname = input("Your name: ")
            print ("Nice to meet you " + yourname + "!")
        else:
            print("My name is " + name + "!")

    elif chat == "i will give you a name":
        name = input("Name: ")
        print ("I like that name " + name + "!" " Whats yours?")
        yourname = input("Your name: ")
        print ("Nice to meet you " + yourname + "!")
    
    elif chat == "quit":
        break
    else:
        print("I dont understand")