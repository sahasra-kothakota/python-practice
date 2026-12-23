import turtle
import random
dan = turtle.Turtle()
dan.shape("circle")
dan.pensize(15)
what_option = input("do you want option 'A'(og) or option 'B'(rgb)").upper()

if what_option == "A":


    colours = [
        "snow", "snow1", "snow2", "snow3", "snow4", "bisque", "bisque1", "bisque2", "bisque3", "bisque4",
        "peach puff", "peachpuff1", "peachpuff2", "peachpuff3", "peachpuff4", "navajo white", "navajowhite1", "navajowhite2", "navajowhite3", "navajowhite4",
        "lemon chiffon", "lemonchiffon1", "lemonchiffon2", "lemonchiffon3", "lemonchiffon4", "cornsilk", "cornsilk1", "cornsilk2", "cornsilk3", "cornsilk4",
        "seashell", "seashell1", "seashell2", "seashell3", "seashell4", "antiquewhite", "antiquewhite1", "antiquewhite2", "antiquewhite3", "antiquewhite4",
        "lavenderblush", "lavenderblush1", "lavenderblush2", "lavenderblush3", "lavenderblush4", "mistyrose", "mistyrose1", "mistyrose2", "mistyrose3", "mistyrose4",
        "pink", "pink1", "pink2", "pink3", "pink4", "lightpink", "lightpink1", "lightpink2", "lightpink3", "lightpink4",
        "hotpink", "hotpink1", "hotpink2", "hotpink3", "hotpink4", "deeppink", "deeppink1", "deeppink2", "deeppink3", "deeppink4",
        "fuchsia", "magenta", "magenta1", "magenta2", "magenta3", "magenta4", "orchid", "orchid1", "orchid2", "orchid3", "orchid4",
        "thistle", "thistle1", "thistle2", "thistle3", "thistle4", "red", "red1", "red2", "red3", "red4",
        "darkred", "crimson", "firebrick", "firebrick1", "firebrick2", "firebrick3", "firebrick4", "indianred", "indianred1", "indianred2", "indianred3", "indianred4",
        "tomato", "tomato1", "tomato2", "tomato3", "tomato4", "coral", "coral1", "coral2", "coral3", "coral4",
        "darkorange", "darkorange1", "darkorange2", "darkorange3", "darkorange4", "orange", "orange1", "orange2", "orange3", "orange4",
        "gold", "gold1", "gold2", "gold3", "gold4", "goldenrod", "goldenrod1", "goldenrod2", "goldenrod3", "goldenrod4",
        "darkgoldenrod", "darkgoldenrod1", "darkgoldenrod2", "darkgoldenrod3", "darkgoldenrod4", "yellow", "yellow1", "yellow2", "yellow3", "yellow4",
        "green yellow", "chartreuse", "chartreuse1", "chartreuse2", "chartreuse3", "chartreuse4", "lawngreen", "lime", "limegreen", "green", "green1", "green2", "green3", "green4",
        "darkgreen", "forestgreen", "seagreen", "seagreen1", "seagreen2", "seagreen3", "seagreen4", "mediumseagreen", "lightseagreen", "darkseagreen", "darkseagreen1", "darkseagreen2", "darkseagreen3", "darkseagreen4",
        "pale green", "palegreen1", "palegreen2", "palegreen3", "palegreen4", "springgreen", "springgreen1", "springgreen2", "springgreen3", "springgreen4", "mediumspringgreen", 
        "olive", "olivedrab", "olivedrab1", "olivedrab2", "olivedrab3", "olivedrab4", "darkolivegreen", "darkolivegreen1", "darkolivegreen2", "darkolivegreen3", "darkolivegreen4", 
        "khaki", "khaki1", "khaki2", "khaki3", "khaki4", "darkkhaki", "lightgoldenrodyellow", "lightyellow", "lightyellow1", "lightyellow2", "lightyellow3", "lightyellow4",
        "aquamarine", "aquamarine1", "aquamarine2", "aquamarine3", "aquamarine4", "mediumaquamarine", "cyan", "cyan1", "cyan2", "cyan3", "cyan4", 
        "darkcyan", "teal", "turquoise", "turquoise1", "turquoise2", "turquoise3", "turquoise4", "darkturquoise", "mediumturquoise", "paleturquoise", "paleturquoise1", "paleturquoise2", "paleturquoise3", "paleturquoise4",
        "lightcyan", "lightcyan1", "lightcyan2", "lightcyan3", "lightcyan4", "azure", "azure1", "azure2", "azure3", "azure4",
        "blue", "blue1", "blue2", "blue3", "blue4", "mediumblue", "darkblue", "navy", "midnightblue",
        "royal blue", "royalblue1", "royalblue2", "royalblue3", "royalblue4", "sky blue", "skyblue1", "skyblue2", "skyblue3", "skyblue4",
        "light sky blue", "lightskyblue1", "lightskyblue2", "lightskyblue3", "lightskyblue4", "deep sky blue", "deepskyblue1", "deepskyblue2", "deepskyblue3", "deepskyblue4",
        "powder blue", "cadet blue", "cadetblue1", "cadetblue2", "cadetblue3", "cadetblue4", "steel blue", "steelblue1", "steelblue2", "steelblue3", "steelblue4",
        "light steel blue", "lightsteelblue1", "lightsteelblue2", "lightsteelblue3", "lightsteelblue4", "aliceblue", "slate blue",
        "dark slate blue", "medium slate blue", "medium purple", "mediumpurple1", "mediumpurple2", "mediumpurple3", "mediumpurple4", "purple", "purple1", "purple2", "purple3", "purple4",
        "indigo", "violet", "violet red", "violetred1", "violetred2", "violetred3", "violetred4", "plum", "plum1", "plum2", "plum3", "plum4",
        "lavender", "indigo",
        "chocolate", "chocolate1", "chocolate2", "chocolate3", "chocolate4", "sienna", "sienna1", "sienna2", "sienna3", "sienna4",
        "saddlebrown", "brown", "brown1", "brown2", "brown3", "brown4", "saddle brown", "sandybrown", "peru", "burlywood", "burlywood1", "burlywood2", "burlywood3", "burlywood4",
        "tan", "tan1", "tan2", "tan3", "tan4", "wheat", "wheat1", "wheat2", "wheat3", "wheat4",
        "blanchedalmond", "papayawhip", "moccasin", "oldlace", "linen", "floralwhite", "ivory", "ivory1", "ivory2", "ivory3", "ivory4",
        "gainsboro", "lightgray", "silver", "darkgray", "gray", "dimgray", "black", "gray1", "gray2", "gray3", "gray4", "gray5",
        "slate gray", "slategray1", "slategray2", "slategray3", "slategray4", "darkslategray", "darkslategray1", "darkslategray2", "darkslategray3", "darkslategray4"
    ]  
    on = True

    directions = [0,90,180,270]
    while on is True:
        for _ in range(2000):
            dan.speed("fastest")
            dan.color(random.choice(colours))
            dan.forward(35)
            dan.setheading(random.choice(directions))
        print("DONE‼️")
        on = False

elif what_option == "B":
    turtle.colormode(255)
    def random_colour():
        r = random.randint(0, 255)
        g = random.randint(0, 255)
        b = random.randint(0, 255)
        rand_color = (r,g,b)
        return rand_color

    directions = [0,90,180,270]
    dan.shape("circle")
    dan.pensize(15)
    dan.speed("fastest")
    on = True
    while on is True:
        for _ in range(2000):
            dan.color(random_colour())
            dan.forward(35)
            dan.setheading(random.choice(directions))
        print("DONE‼️")
        on = False
    
    

    screen = turtle.Screen()
    screen.exitonclick()