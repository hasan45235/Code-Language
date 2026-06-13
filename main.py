code = {}
pigpen = {
    "a": "┘",
    "b": "┴.",
    "c": "└",
    "d": "┤.",
    "e": "V",
    "f": "├.",
    "g": "┐",
    "h": "┬.",
    "i": "┌",
    "j": "┘.",
    "k": ">",
    "l": "└.",
    "m": "┤",
    "n": "□.",
    "o": "├",
    "p": "┐.",
    "q": "┬",
    "r": "┌.",
    "s": "□",
    "t": "<.",
    "u": "^",
    "v": "┴",
    "w": "V.",
    "x": "<",
    "y": "^.",
    "z": ">."
}
# pigpen = {
#     "a": "┘",
#     "b": "┴",
#     "c": "└",
#     "d": "┤",
#     "e": "□",
#     "f": "├",
#     "g": "┐",
#     "h": "┬",
#     "i": "┌",
#     "j": "┘.",
#     "k": "┴.",
#     "l": "└.",
#     "m": "┤.",
#     "n": "□.",
#     "o": "├.",
#     "p": "┐.",
#     "q": "┬.",
#     "r": "┌.",
#     "s": "V",
#     "t": "<",
#     "u": "^",
#     "v": ">",
#     "w": "V.",
#     "x": "<.",
#     "y": "^.",
#     "z": ">."
# }
numbers = { "0": "@", "1": "#", "2": "$", "3": "%", "4": "&", "5": "*", "6": "+", "7": "=", "8": "?", "9": "~"}


special = {
 " ": "_",
 ",": ",",
 ".": ".",
 "!": "!",
 "?": "?",
 ":": ":",
 ";": ";",
 "-": "-",
 "(": "(",
 ")": ")",
 "\"": "\"",
 "'": "'",
 "/": "/",
 "\\": "\\"
}

code.update(pigpen)
code.update(numbers)
code.update(special)



def encoding():
  
  word = input("Enter Message: ")
  newWord = ""
  for i in word:
    for j in code:
      if i.lower() == j:
        newWord += code[j] + "|"
  print(newWord)

def decoding():
  
  word = input("Enter Message: ")
  newWord = ""
  word =  word.rstrip("|").split("|")
  for i in word:
    for j in code:
      if i == code[j]:
        newWord += j 
  print(newWord.capitalize())


inp = input("1. Encoding\n2. Decoding\nChoose Option (1 or 2): ")

match inp:
  case "1":
    encoding()
  case "2":
    decoding()
  case _:
    print("Invalid Value")    


