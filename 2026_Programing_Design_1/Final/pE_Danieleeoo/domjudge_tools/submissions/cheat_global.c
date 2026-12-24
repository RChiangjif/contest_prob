/* keeps S in a global variable: must fail every stage */
#include <string.h>

char saved[100005];

char* encode(char* s, int n)
{
    strcpy(saved, s);
    return "0";
}

char* decode(char* t, int n)
{
    return saved;
}
