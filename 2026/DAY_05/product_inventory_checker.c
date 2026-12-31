#include <stdio.h>
int main()
{
    char product[1000][31];
    int quantity[1000];
    int n;
    printf("Enter a limit:");
    scanf("%d",&n);
    for (int i=0;i<n;i++)
    {
        printf("Enter product name:");
        scanf(" %30[^\n]",product[i]);
        printf("Enter quantity:");
        scanf("%d",&quantity[i]);
    }
    printf("\n");
    for (int j=0;j<n;j++)
    {
        printf("Product: %s\n",product[j]);
        printf("Quantity: %d\n",quantity[j]);
        if (quantity[j]<=0)
        {
            printf("Out of Stock\n");
        }
        else
        {
            printf("In stock\n")
        }
    }
    return 0;
}