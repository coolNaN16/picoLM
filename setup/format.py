import glob

text_array = ""
text = ""

input_file_paths = glob.glob("../setup/inputs/*")

for paths in input_file_paths:
    file = open(paths)
    text += " " + file.read()
    # text = text.lower()
    text = text.replace(".", " .")
    text = text.replace(",", " ,")
    text = text.replace("?", " ?")
    text = text.replace("!", " !")
    text = text.replace(";", " ;")
    text = text.replace(":", " :")
    text = text.replace('"', "")
    text = text.replace("'", "")
    text = text.replace("(", "")
    text = text.replace(")", "")
text_array = text.split()

print(text_array) # works

list_array = {}
word_count = 0

for i in range(len(text_array)):
    if i == 0:
        list_array[text_array[i]] = []
        word_count += 1
        continue
    if not text_array[i] in list_array:
        list_array[text_array[i]] = []
        word_count += 1
    if not text_array[i] in list_array[text_array[i-1]]:
        list_array[text_array[i-1]].append(text_array[i])
#     if i < len(text_array) - 1:
#             if text_array[i+1] in [".", ",", "!", "?", ":", ";"]:
#                 continue
#             combined = text_array[i] + " " + text_array[i+1]
#             if not combined in list_array:
#                 list_array[combined] = []
#                 word_count += 1
#             if not combined in list_array[text_array[i-1]]:
#                 list_array[text_array[i-1]].append(combined)

# list_array = {k: v for k, v in list_array.items() if v}


print(list_array)

with open("../src/markov_data.h", "w") as out_file:
    out_file.write(f"""
#ifndef MARKOV_DATA
#define MARKOV_DATA
#include "picoLM.h"

#define WORD_COUNT {word_count}

word_node nodes[WORD_COUNT] = """)


with open("../src/markov_data.h", "a") as out_file:
    out_file.write("{")
    count = 0
    for word in list_array:
        count += 1
        out_file.write("{")
        out_file.write(f'"{word}", {{')
        next_count = 0
        for next_word in list_array[word]:
            if not next_count == len(list_array[word]) - 1:
                out_file.write(f'"{next_word}",')
            else:
                out_file.write(f'"{next_word}"')
        if not count == len(list_array):
            out_file.write("}},")
        else:
            out_file.write("}}")
    out_file.write("};")
    out_file.write("""
#endif
""")
            
    

