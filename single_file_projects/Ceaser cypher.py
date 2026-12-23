print('''
  / __\___  __ _ ___  ___ _ __    / __\   _ _ __ | |__   ___ _ __  
 / /  / _ \/ _` / __|/ _ \ '__|  / / | | | | '_ \| '_ \ / _ \ '__| 
/ /__|  __/ (_| \__ \  __/ |    / /__| |_| | |_) | | | |  __/ |    
\____/\___|\__,_|___/\___|_|    \____/\__, | .__/|_| |_|\___|_|    
                                      |___/|_|                     ''')


alphabet = ['a','b','c','d','e','f','g','h','i','j','k','l','m','n','o','p','q','r','s','t','u','v','w','x','y','z']
direction = input("Type 'encode' to encrypt, Type 'decode' to decrypt:\n").lower()
text = input("Type your message here:\n")
shift = int(input("Type your shift number:\n"))

#~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
#it can also be done like this:-
#def encrypt (original_text,shift_amount):
#   cipher_text = ""
#   for letter in original_text:
#       shifted_position = alphabet.index(letter) + shift_amount
#       shifted positin %= len(alphabet)

#I did like this with the help of AI :-
def encrypt(original_text, shift_amount):
    empty_text = "" 
    for letter in original_text:
        if letter in alphabet:
            position = alphabet.index(letter)
            new_position = (position + shift_amount) % 26
            empty_text += alphabet[new_position]
        else:
            empty_text += letter 
    print(f"The encoded text is: {empty_text}")

#~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

def decrypt(original_text, shift_amount):
    empty_text = ""
    for letter in original_text:
        if letter in alphabet:
            position = alphabet.index(letter)
            new_position = (position - shift_amount) % 26
            empty_text += alphabet[new_position]
        else:
            empty_text += letter
    print(f"the decoded text is: {empty_text}")


if direction == "encode":
    encrypt(original_text=text, shift_amount=shift)
elif direction == "decode":
    decrypt(original_text=text, shift_amount=shift)