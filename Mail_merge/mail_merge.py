PLACE_HOLDER = "[name]"


with open("invited_names.txt") as names_file:
    names = names_file.readlines()

with open("starting_letter.txt") as base:
    letter_contents = base.read()
    for name in names:
        no_extra_line = name.strip()
        new_letter = letter_contents.replace(PLACE_HOLDER, no_extra_line)
        print(new_letter)

        with open(f"letters/letter_for_{no_extra_line}.docx", mode= "w") as final_letter:
            final_letter.write(new_letter)