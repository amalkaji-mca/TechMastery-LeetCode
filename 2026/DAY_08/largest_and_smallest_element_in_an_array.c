#include <stdio.h>
int main()
{
    int ar[100];
    int n;
    printf("Enter number of elements to store in the array:");
    scanf("%d",&n);
    for (int i=0;i<n;i++)
    {
        int number;
        printf("Enter an element:");
        scanf("%d",&number);
        ar[i]=number;
    }
    int small=ar[0];
    int large=ar[0];
    for (int i=0;i<n;i++)
    {
        if (small>ar[i])
        {
            small=ar[i];
        }
        if (large<ar[i])
        {
            large=ar[i];
        }
    }
    printf("Smallest number is %d\nLargest number is %d",small,large);
    return 0;
}