import random
colour = ["red","light red","dark red","orange","light orange","dark orange","yellow","light yellow","dark yellow","muted yellow","bright yellow","yellow orchid","muted orange","bright orange","muted red","bright red","vermellion","green","dark green","mint green","olive green","emerald green","muted green","acid green","yellow green","leaf green","terquoise","blue","cobalt blue","cerulian","ultramarine blue","dark blue","sky blue","light blue","muted blue","violet","purple","lavender","dark purple","light purple","muted purple","lilac","pink","light pink","dark pink","fusha","rose gold"]
colour_wanted = int(input("How many colours do you want?3, 4 or 5?  "))


if colour_wanted == 3:
    print (random.choice(colour))
    print (random.choice(colour))
    print (random.choice(colour))
    print(" ")
elif colour_wanted == 4:
    print (random.choice(colour))
    print (random.choice(colour))
    print (random.choice(colour))
    print (random.choice(colour))
    print(" ")
elif colour_wanted == 5:
    print (random.choice(colour))
    print (random.choice(colour))
    print (random.choice(colour))
    print (random.choice(colour))
    print (random.choice(colour))
    print(" ")
    
    
neutrals_yes_or_no = input("Do you want me to pick the neutrals?yes or no (write in only lowercase letters)  ")
neutrals = ["black","white","light gray cool","dark gray cool","light gray warm","dark gray warm","tan","beige","skin tone","dark brown","light brown","medium brown"]

if neutrals_yes_or_no == "yes":
    neutrals_wanted = int(input("how many neutrals do you want? 2, 3, 4 or 5?  "))
    if neutrals_wanted == 2:
        print (random.choice(neutrals))
        print (random.choice(neutrals))
    elif neutrals_wanted == 3:
        print (random.choice(neutrals))
        print (random.choice(neutrals))
        print (random.choice(neutrals))
    elif neutrals_wanted == 4:
        print (random.choice(neutrals))
        print (random.choice(neutrals))
        print (random.choice(neutrals))
        print (random.choice(neutrals))
    elif neutrals_wanted == 5:
        print (random.choice(neutrals))
        print (random.choice(neutrals))
        print (random.choice(neutrals))
        print (random.choice(neutrals))
        print (random.choice(neutrals))
elif neutrals_yes_or_no == "no":
    print("ok :)")
    
    
topic_yes_or_no = input("Do you want me to pick what you draw?yes or no (write in only lowercase letters)  ")
topic = ["mythical creatures","under the sea","animals","portrait","landscape","still life","fariy tales","Architecture","Abstract","Patterns"]

if topic_yes_or_no == "yes":
    print (random.choice(topic))
elif topic_yes_or_no == "no":
    print ("ok you all set\nhappy drawing :)")