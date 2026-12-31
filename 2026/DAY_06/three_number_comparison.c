#include <stdio.h>
int main()
{
    int a,b,c;
    printf("Enter first number:");
    scanf("%d",&a);
    printf("Enter second number:");
    scanf("%d",&b);
    printf("Enter third number:");
    scanf("%d",&c);
    if (a>b && a>c)
    {
        printf("%d is the greatest number",a);
    }
    else if (b>a && b>c)
    {
        printf("%d is the greatest number",b);
    }
    else if (c>a && c>b)
    {
        printf("%d is the greatest number",c);
    }
    else if (a==b && b==c)
    {
        printf("Three numbers are equal");
    }
    else if (a==c)
    {
        if (a>b)
        {
            printf("%d is the greatest number since first and third number are same and greatest",c);
        }
    }
    else if (b==c)
    {
        if (a<b)
        {
            printf("%d is the greatest number since third and second number are same and greatest",c);
        }
    }
    else if (b==a)
    {
        if (c<b)
        {
            printf("%d is the greatest number since first and second number are same and greatest",b);
        }
    }
    return 0;
}