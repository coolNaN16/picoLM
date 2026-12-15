#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>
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
void generate(char* last_word) {
    // count++;
    // if (count > max_count) {
    //     return;
    // }
    if (strcmp(last_word, "PROGRAM_START") == 0) {
        int chosen_index = rand() % arrlen(nodes);
        char* word = nodes[chosen_index].word;
        printf("%s", word);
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
                            return;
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