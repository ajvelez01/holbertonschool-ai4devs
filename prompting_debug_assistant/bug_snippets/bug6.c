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

    for (i = 0; i <= n; i++)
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
    print_squares(5);
    return (0);
}
