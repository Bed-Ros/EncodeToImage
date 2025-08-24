from PIL import Image, ImageDraw
import math


def text_to_morze(text):
    table = {
        "A": "10111",
        "B": "111010101",
        "C": "11101011101",
        "D": "1110101",
        "E": "1",
        "F": "101011101",
        "G": "111011101",
        "H": "1010101",
        "I": "101",
        "J": "1011101110111",
        "K": "111010111",
        "L": "101110101",
        "M": "1110111",
        "N": "11101",
        "O": "11101110111",
        "P": "10111011101",
        "Q": "1110111010111",
        "R": "1011101",
        "S": "10101",
        "T": "111",
        "U": "1010111",
        "V": "101010111",
        "W": "101110111",
        "X": "11101010111",
        "Y": "1110101110111",
        "Z": "11101110101",
        "0": "1110111011101110111",
        "1": "10111011101110111",
        "2": "101011101110111",
        "3": "1010101110111",
        "4": "10101010111",
        "5": "101010101",
        "6": "11101010101",
        "7": "1110111010101",
        "8": "111011101110101",
        "9": "11101110111011101",
        "'": "1011101110111011101",
        "?": "101011101110101",
        "!": "1110101110101110111",
        ":": "11101110111010101",
        ",": "1110111010101110111",
        "@": "10111011101011101",
        "+": "1011101011101",
        "_": "10101110111010111",
        "-": "111010101010111",
        ".": "10111010111010111",
        ";": "11101011101011101",
        "(": "111010111011101",
        ")": "1110101110111010111",
    }
    space_for_symbols = "0" * 3
    space_for_words = "0" * 7
    words = text.upper().split()
    result = ""
    for word in words:
        for symbol in word:
            result += table[symbol] + space_for_symbols
        result = result[:-len(space_for_symbols)] + space_for_words
    return result[:-len(space_for_words)]


def main():
    input_str = """Well done, my little decoder! Write me that you've cracked the code.
    We're no strangers to love
    You know the rules and so do I
    A full commitment's what I'm thinking of
    You wouldn't get this from any other guy
    
    I just wanna tell you how I'm feeling
    Gotta make you understand
    
    Never gonna give you up, never gonna let you down
    Never gonna run around and desert you
    Never gonna make you cry, never gonna say goodbye
    Never gonna tell a lie and hurt you
    
    We've known each other for so long
    Your heart's been aching but you're too shy to say it
    Inside we both know what's been going on
    We know the game and we're gonna play it
    
    And if you ask me how I'm feeling
    Don't tell me you're too blind to see
    
    Never gonna give you up, never gonna let you down
    Never gonna run around and desert you
    Never gonna make you cry, never gonna say goodbye
    Never gonna tell a lie and hurt you
    
    Never gonna give you up, never gonna let you down
    Never gonna run around and desert you
    Never gonna make you cry, never gonna say goodbye
    Never gonna tell a lie and hurt you
    
    (Ooh give you up)
    (Ooh give you up)
    (Ooh) never gonna give, never gonna give (give you up)
    (Ooh) never gonna give, never gonna give (give you up)
    
    We've known each other for so long
    Your heart's been aching but you're too shy to say it
    Inside we both know what's been going on
    We know the game and we're gonna play it
    
    I just wanna tell you how I'm feeling
    Gotta make you understand
    
    Never gonna give you up, never gonna let you down
    Never gonna run around and desert you
    Never gonna make you cry, never gonna say goodbye
    Never gonna tell a lie and hurt you
    
    
    We're no strangers to love
    You know the rules and so do I
    A full commitment's what I'm thinking of
    You wouldn't get this from any other guy
    
    I just wanna tell you how I'm feeling
    Gotta make you understand
    
    Never gonna give you up, never gonna let you down
    Never gonna run around and desert you
    Never gonna make you cry, never gonna say goodbye
    Never gonna tell a lie and hurt you
    
    We've known each other for so long
    Your heart's been aching but you're too shy to say it
    Inside we both know what's been going on
    We know the game and we're gonna play it
    
    And if you ask me how I'm feeling
    Don't tell me you're too blind to see
    
    Never gonna give you up, never gonna let you down
    Never gonna run around and desert you
    Never gonna make you cry, never gonna say goodbye
    Never gonna tell a lie and hurt you
    
    Never gonna give you up, never gonna let you down
    Never gonna run around and desert you
    Never gonna make you cry, never gonna say goodbye
    Never gonna tell a lie and hurt you
    
    (Ooh give you up)
    (Ooh give you up)
    (Ooh) never gonna give, never gonna give (give you up)
    (Ooh) never gonna give, never gonna give (give you up)
    
    We've known each other for so long
    Your heart's been aching but you're too shy to say it
    Inside we both know what's been going on
    We know the game and we're gonna play it
    
    I just wanna tell you how I'm feeling
    Gotta make you understand
    
    Never gonna give you up, never gonna let you down
    Never gonna run around and desert you
    Never gonna make you cry, never gonna say goodbye
    Never gonna tell a lie and hurt you
    
    
    We're no strangers to love
    You know the rules and so do I
    A full commitment's what I'm thinking of
    You wouldn't get this from any other guy
    
    I just wanna tell you how I'm feeling
    Gotta make you understand
    
    Never gonna give you up, never gonna let you down
    Never gonna run around and desert you
    Never gonna make you cry, never gonna say goodbye
    Never gonna tell a lie and hurt you
    
    We've known each other for so long
    Your heart's been aching but you're too shy to say it
    Inside we both know what's been going on
    We know the game and we're gonna play it
    
    And if you ask me how I'm feeling
    Don't tell me you're too blind to see
    
    Never gonna give you up, never gonna let you down
    Never gonna run around and desert you
    Never gonna make you cry, never gonna say goodbye
    Never gonna tell a lie and hurt you
    
    Never gonna give you up, never gonna let you down
    Never gonna run around and desert you
    Never gonna make you cry, never gonna say goodbye
    Never gonna tell a lie and hurt you
    
    (Ooh give you up)
    (Ooh give you up)
    (Ooh) never gonna give, never gonna give (give you up)
    (Ooh) never gonna give, never gonna give (give you up)
    
    We've known each other for so long
    Your heart's been aching but you're too shy to say it
    Inside we both know what's been going on
    We know the game and we're gonna play it
    
    I just wanna tell you how I'm feeling
    Gotta make you understand
    
    Never gonna give you up, never gonna let you down
    Never gonna run around and desert you
    Never gonna make you cry, never gonna say goodbye
    Never gonna tell a lie and hurt you"""
    morze_str = text_to_morze(input_str)
    print("Длина морзе сообщния = ", len(morze_str))
    height = width = math.ceil(math.sqrt(len(morze_str)))
    print("Разрешение изображения = ", width, "x", height)
    image = Image.new("1", (width, height))
    draw = ImageDraw.Draw(image)
    h = w = 0
    for i in morze_str:
        if w == width:
            w = 0
            h += 1
        draw.point((w, h), int(i))
        w += 1
    image.save("image.png")


if __name__ == '__main__':
    main()
