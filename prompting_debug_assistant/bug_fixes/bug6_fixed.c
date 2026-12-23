#include <stdio.h>

/**
 * print_squares - print the squares of the first n numbers
 * @n: how many squares to print
 *
 * Return: nothing
 */
void print_squares(int n)
{
    int squares[5];
    int i;

    for (i = 0; i < n; i++)
    {
        squares[i] = i * i;
    }
    for (i = 0; i < n; i++)
    {
        printf("%d\n", squares[i]);
    }
}

int main(void)
{
    printf("n=0 (expect no output):\n");
    print_squares(0);
    printf("n=5 (expect 0 1 4 9 16):\n");
    print_squares(5);
    return (0);
}
