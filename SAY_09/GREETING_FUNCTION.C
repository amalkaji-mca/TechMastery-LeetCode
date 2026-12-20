#include <stdio.h>
void greet();
int main()
{
    for (int i=0;i<3;i++)
    {
        greet();
    }
    return 0;
}
void greet()
{
    printf("Welcome to C Programming!\n");
}