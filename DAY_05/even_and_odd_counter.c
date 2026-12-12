#include <stdio.h>
int main()
{
    int n;
    printf("Enter number of elements:");
    scanf("%d",&n);
    int i;
    int num;
    int e=0,o=0;
    for (i=1;i<=n;i++)
    {
        printf("Enter a number:");
        scanf("%d",&num);
        if (num%2==0)
        {
            e++;
        }
        else
        {
            o++;
        }
    }
    printf("Number of even number=%d\n",e);
    printf("Number of odd numbers=%d\n",o);
    return 0;
}
