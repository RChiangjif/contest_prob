#include <stdio.h>
#include <string.h> // necessary for strlen(char*)

char* encode(char* s, int n);
char* decode(char* t, int n);

int main()
{
    char snd[] = "hmmmmm";
    char* t = encode(snd, strlen(snd));
    char* rcv = decode(t, strlen(snd));
    printf("send:    %s\n", snd);
    printf("binary:  %s\n", t);
    printf("receive: %s\n", rcv);
    return 0;
}
