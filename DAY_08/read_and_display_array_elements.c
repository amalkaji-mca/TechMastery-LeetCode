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
    printf("The elemets of the array are-:\n");
    for (int i=0;i<n;i++)
    {
        printf("%d\n",ar[i]);
    }
    return 0;
}