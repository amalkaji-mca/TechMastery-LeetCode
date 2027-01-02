#include <stdio.h>
int main()
{
    int a,b;
    int s;
    printf("Enter first number:");
    scanf("%d",&a);
    printf("Enter second number:");
    scanf("%d",&b);
    s=a+b;
    printf("The sum of %d and %d is %d\n",a,b,s);
    return 0;
}