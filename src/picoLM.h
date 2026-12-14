#ifndef picoLM
#define picoLM
#define max_next 10000

typedef struct {
    char* word;
    char* next_words[max_next];
} word_node;

#endif