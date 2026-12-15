#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>
#include <ctype.h>
#include "picoLM.h"
#include "markov_data.h"

#define arrlen(arr) (sizeof(arr) / sizeof(arr[0]))
#define is_a_punc(word) (strcmp(word, "?") == 0 || strcmp(word, "!") == 0 || strcmp(word, ".") == 0 || strcmp(word, ",") == 0 || strcmp(word, ";") == 0 || strcmp(word, ":") == 0)


// Subject + Verb + Object
// LLM <- LameLanguageModel

// nodes[i].word
// nodes[i].next_words[j]

int count = 0;
int max_count = 100;
int sentence_count = 0;
int max_sentence = 3;
void generate(char* last_word) {
    // count++;
    // if (count > max_count) {
    //     return;
    // }
    if (strcmp(last_word, "PROGRAM_START") == 0) {
        int chosen_index = rand() % arrlen(nodes);
        char* word = nodes[chosen_index].word;
        char first_letter = toupper(word[0]);
        int i = 0;
        while (word[i] != '\0') {
            if (i == 0) {
                printf("%c", first_letter);
            } else {
                printf("%c", word[i]);
            }
            i++;
        }
        generate(word);
        return;
    } else {
        for (int i = 0; i < arrlen(nodes); i++) {
            if (strcmp(nodes[i].word, last_word) == 0) {
                while (1) {
                    char* word = nodes[i].next_words[rand() % arrlen(nodes[i].next_words)];
                    // char* word = nodes[i].next_words[0];
                    if (word == NULL) {
                        // printf("c is empty\n");
                    } else {
                        if (is_a_punc(word)) {
                           printf("%s", word); 
                        } else {
                            printf(" %s", word);
                        }
                        if (strcmp(word, "?") == 0 || strcmp(word, "!") == 0 || strcmp(word, ".") == 0) {
                            sentence_count++;
                            if (sentence_count > max_sentence) {
                                return;
                            }
                        }
                        generate(word);
                        return;
                    }
                }

            }
        }
    }
}

int main(int argc, char* argv[]) {
    srand(time(NULL));
    printf("\n%s\n\n", "Starting!");
    generate("PROGRAM_START");
    printf("\n\nFinished!\n");
}