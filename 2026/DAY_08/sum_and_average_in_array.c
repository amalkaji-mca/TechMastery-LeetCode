#include <stdio.h>
int main()
{
    int ar[100];
    int n;
    float s=0;
    printf("Enter number of elements to store in the array:");
    scanf("%d",&n);
    for (int i=0;i<n;i++)
    {
        int number;
        printf("Enter an element:");
        scanf("%d",&number);
        ar[i]=number;
    }
    for (int i=0;i<n;i++)
    {
        s+=ar[i];
    }
    float avg = s / n;
    printf("Sum=%f\nAverage=%f",s,avg);
    return 0;
}