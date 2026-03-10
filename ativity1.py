# with open("codingal.txt", "w") as file:
   # file.write("Hi! I am a penguin and i am 1 year old.")
   # file.close()

with open("codingal.txt", "r") as file:
    data = file.readlines()
    print("words in this files are .....")
    for line in data:
        word = line.split()
        print(word)
file.close()