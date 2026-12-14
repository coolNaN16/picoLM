#ifndef picoLM
#define picoLM
#define max_next 6092

typedef struct {
    char* word;
    char* next_words[max_next];
} word_node;

#endif