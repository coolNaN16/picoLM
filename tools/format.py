# from collections import defaultdict

# text += (" PROGRAM FINISHED")

from collections import defaultdict
import json
import re

# ================= CONFIGURATION =================
INPUT_FILE = "../tools/input.txt"  # Any plain text file
OUTPUT_FILE = "../src/markov_data.h"  # Generated C header path

LOWERCASE = True  # True: "holmes" | False: "Holmes"
KEEP_PUNCTUATION = True  # Keep . , ! ? ; as separate tokens
KEEP_EM_DASHES = True  # Convert -- / — into standalone em-dash tokens
USE_ASCII_DASH = False  # True: "--" | False: "—" (UTF-8)
STRIP_QUOTES = True  # Remove " ' “ ” to prevent unmatched quotes
# =================================================

with open(INPUT_FILE, "r", encoding="utf-8") as f:
  text = f.read()

# 1. Normalize dashes and quotes
dash_token = "--" if USE_ASCII_DASH else "—"
if KEEP_EM_DASHES:
  text = re.sub(r"--+|—|–", f" {dash_token} ", text)
else:
  text = re.sub(r"--+|—|–", " ", text)

if STRIP_QUOTES:
  text = re.sub(r'["“”]', "", text)
  # Only strip standalone single quotes, keeping apostrophes inside words (e.g., Holmes's)
  text = re.sub(r"(?<!\w)['‘’]|['‘’](?!\w)", "", text)

# Normalize curly apostrophes inside words to straight apostrophes
text = text.replace("’", "'")

# 2. Build dynamic regex based on your toggles
word_pattern = r"[A-Za-z0-9]+(?:['-][A-Za-z0-9]+)*"
extra_tokens = []

if KEEP_PUNCTUATION:
  extra_tokens.append(r"[.,!?;]")
if KEEP_EM_DASHES:
  extra_tokens.append(re.escape(dash_token))

pattern = "|".join([word_pattern] + extra_tokens)
tokens = re.findall(pattern, text)

if LOWERCASE:
  tokens = [t.lower() for t in tokens]

# 3. Build Markov transition table
next_words = defaultdict(list)
for current_word, next_word in zip(tokens, tokens[1:]):
  next_words[current_word].append(next_word)

# Loop the last token back to the first so the C generator never hits a dead end
if tokens:
  next_words[tokens[-1]].append(tokens[0])

max_next = max((len(followers) for followers in next_words.values()), default=1)

# 4. Write C header file
with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
  f.write("#ifndef MARKOV_DATA\n")
  f.write("#define MARKOV_DATA\n")
  f.write(f"#define WORD_COUNT {len(next_words)}\n")
  f.write(f"#define MAX_NEXT {max_next}\n\n")

  f.write("word_node nodes[WORD_COUNT] = {\n")
  for word, followers in next_words.items():
    escaped_word = json.dumps(word, ensure_ascii=USE_ASCII_DASH)
    escaped_followers = ", ".join(
        json.dumps(w, ensure_ascii=USE_ASCII_DASH) for w in followers
    )
    f.write(f"    {{{escaped_word}, {{{escaped_followers}}}}},\n")
  f.write("};\n")
  f.write("#endif\n")

print(f"Done! MAX_NEXT = {max_next}, WORD_COUNT = {len(next_words)}")


# end = 0
# start = 0

# for i in range(len(text)):
#     if text[i] == " ":
#         end = i
#         word = text[i]
#         for j in range(end, 0, 1):
#             if text[j] == " ":
#                 start = j
# RIP Code, killed by .split()
