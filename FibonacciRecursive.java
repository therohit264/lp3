import java.math.BigInteger;
import java.util.Scanner;

public class FibonacciRecursive {
    // Direct recursive definition used to demonstrate recursion.
    static BigInteger fibonacci(int n) {
        if (n == 0) {
            return BigInteger.ZERO;
        }
        if (n == 1) {
            return BigInteger.ONE;
        }
        return fibonacci(n - 1).add(fibonacci(n - 2));
    }

    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);

        System.out.print("Enter the number of terms (maximum 35 for this simple recursive version): ");
        int n = sc.nextInt();

        if (n <= 0 || n > 35) {
            System.out.println("Please enter a number between 1 and 35.");
            sc.close();
            return;
        }

        System.out.println("Fibonacci Series:");
        for (int i = 0; i < n; i++) {
            System.out.print(fibonacci(i) + " ");
        }
        System.out.println();
        sc.close();
    }
}
