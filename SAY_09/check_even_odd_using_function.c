#include <stdio.h>
void check();
int main()
{
    check();
    return 0;
}
void check()
{
    int a;
    printf("Enter a number:");
    scanf("%d",&a);
    if (a%2==0)
    {
        printf("The entered number %d is even",a);
    }
    else
    {
        printf("The entered number %d is odd",a);
    }
}