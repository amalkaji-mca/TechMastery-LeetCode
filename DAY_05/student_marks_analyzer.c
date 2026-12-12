#include <stdio.h>
void analysis();
int main()
{
    analysis();
    return 0;
}
void analysis()
{
    char name[50];
    double maths,english,science,total,avg;
    printf("Enter your name:");
    scanf("%49[^\n]",name);
    printf("Enter marks obtained for maths:");
    scanf("%lf",&maths);
    printf("Enter marks obtained for english:");
    scanf("%lf",&english);
    printf("Enter marks obtained for science:");
    scanf("%lf",&science);
    total=maths+english+science;
    avg=total/3;
    printf("Student: %s\n",name);
    printf("Total: %f\n",total);
    printf("Average: %f\n",avg);
    if (avg>=50)
    {
        printf("Result: Pass\n");
    }
    else
    {
        printf("Result: Fail\n");
    }
}