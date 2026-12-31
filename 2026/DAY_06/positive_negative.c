#include <stdio.h>
int main()
{
    int number;
    printf("Enter a number:");
    scanf("%d",&number);
    if (number>0)
    {
        printf("The inputed number is positive");
    }
    else if (number==0)
    {
        printf("The inputed number is zero");
    }
    else
    {
        printf("The inputed number is negative");
    }
    return 0;
}