#include <stdio.h>
#include <stdlib.h>
#include <stdbool.h>
#include <string.h>

#define MAX_IDS (1 << 16)
#define MAX_UNIQUE_IDS 1000 
#define TOP_N_IDS 3  
  
typedef struct entry { 
    unsigned id;  
    unsigned count;  
} Entry;  
  
static int entry_compare(const void* e1_, const void* e2_) {
    const Entry* e1 = e1_;
    const Entry* e2 = e2_;
    if (e1->count > e2->count)
        return 1;
    else if (e1->count == e2->count)
        return 0; 
    else 
        return -1;
}

unsigned long long mult_top_3(unsigned ids[], unsigned n) {
    Entry entries[MAX_UNIQUE_IDS] = {0};

    for (unsigned i = 0; i < n; ++i) {
        unsigned curr_id = ids[i];

        for (int j = 0; j < MAX_UNIQUE_IDS; ++j) {
            if (curr_id == entries[j].id || entries[j].count == 0) {
                entries[j].id = curr_id;
                entries[j].count++;
                break;
            }
        }
    }

    qsort(entries, MAX_UNIQUE_IDS, sizeof(Entry), entry_compare);

    unsigned long long product = 1;

    for (unsigned i = 0; i < TOP_N_IDS; ++i) {
        product *= entries[i].id;
    }

    return product;
}

int main(void) {
    unsigned ids[MAX_IDS];

    FILE* file = fopen("day_1.txt", "r");

    if (file == NULL)
        return 1;

    char line[32];
    unsigned i = 0;

    while (i < MAX_IDS && fgets(line, sizeof(line), file) != NULL) {
        ids[i++] = (unsigned) strtoul(line, NULL, 10);
    }

    fclose(file);

    unsigned long long prod = mult_top_3(ids, i);

    printf("%llu\n", prod);

    return 0;
}
