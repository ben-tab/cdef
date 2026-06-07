#include <stdio.h>

int addIntegers(int num1, int num2);
int subtractIntegers(int num1, int num2);
int multiplyIntegers(int num1, int num2);
int divideIntegers(int num1, int num2);

int main() {
  printf("welcome to goyim calculator \n");

  while (1) {

    int a, b;
    char op;
    scanf("%d", &a);
    scanf(" %c", &op);
    scanf("%d", &b);

    int result;

    switch (op) {

    case '+':
      result = addIntegers(a, b);
      break;
    case '-':
      result = subtractIntegers(a, b);
      break;
    case '*':
      result = multiplyIntegers(a, b);
      break;
    case '/':
      result = divideIntegers(a, b);
      break;
    default:
      printf("invaaaaalid!!!! try again\n\n");
      continue;
    }

    printf("%d %c %d = %d\n\n", a, op, b, result);
  }

  return 0;
}

int addIntegers(int num1, int num2) { return (num1 + num2); }
int subtractIntegers(int num1, int num2) { return (num1 - num2); }
int multiplyIntegers(int num1, int num2) { return (num1 * num2); }
int divideIntegers(int num1, int num2) { return (num1 / num2); }
