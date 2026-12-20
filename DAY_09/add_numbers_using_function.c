#include <stdio.h>
void add();
int main()
{
    add();
    return 0;
}
void add()
{
    int a,b;
    printf("Enter first number:");
    scanf("%d",&a);
    printf("Enter second number:");
    scanf("%d",&b);
    int s=a+b;
    printf("Sum=%d",s);
}