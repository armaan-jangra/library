print("Welcome")

def run():
    print(" press 1 for continue")
    print("press 2 for exit")

    a = int(input("press number for continue & exit"))

    if a==1:
        book()
    elif a==2:
        print("thanks for visit")



def book():
    print("press 1 for book1")
    print("press 1 for book1") 
    print("press 1 for book1")
    print("press 1 for book1")


    b=int(input("enter book number to continue"))
    if b==1:
        print("Mahabharat:--The Mahabharata is an ancient Indian epic about the great war between the Pandavas and the Kauravas.")

        run()
        
    elif b==2:
        print("Ramayan:--The Ramayana is an ancient Indian epic that tells the story of Lord Rama’s quest to rescue Sita from Ravana.")

        run()

    elif b==3:
        print("Hanuman chalisa:--The Hanuman Chalisa is a devotional hymn praising Lord Hanuman’s strength, devotion, and courage.")

        run()
book()
        
