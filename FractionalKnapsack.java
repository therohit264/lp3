import java.util.Arrays;
import java.util.Scanner;

public class FractionalKnapsack {
    static class Item {
        int value;
        int weight;
        int originalIndex;
        double ratio;

        Item(int value, int weight, int originalIndex) {
            this.value = value;
            this.weight = weight;
            this.originalIndex = originalIndex;
            this.ratio = (double) value / weight;
        }
    }

    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);

        System.out.print("Enter number of items: ");
        int n = sc.nextInt();
        if (n <= 0) {
            System.out.println("Number of items must be greater than zero.");
            sc.close();
            return;
        }

        Item[] items = new Item[n];
        for (int i = 0; i < n; i++) {
            System.out.print("Enter profit and positive weight of item " + (i + 1) + ": ");
            int profit = sc.nextInt();
            int weight = sc.nextInt();
            if (profit < 0 || weight <= 0) {
                System.out.println("Profit must be non-negative and weight must be positive.");
                sc.close();
                return;
            }
            items[i] = new Item(profit, weight, i);
        }

        System.out.print("Enter knapsack capacity: ");
        int capacity = sc.nextInt();
        if (capacity < 0) {
            System.out.println("Capacity cannot be negative.");
            sc.close();
            return;
        }

        // Greedy choice: consider the item with the highest profit per unit weight first.
        Arrays.sort(items, (a, b) -> Double.compare(b.ratio, a.ratio));

        double totalProfit = 0.0;
        double[] fractions = new double[n]; // kept in the same order as the input items
        int remainingCapacity = capacity;

        for (Item item : items) {
            if (remainingCapacity == 0) break;

            if (item.weight <= remainingCapacity) {
                fractions[item.originalIndex] = 1.0;
                totalProfit += item.value;
                remainingCapacity -= item.weight;
            } else {
                double fraction = (double) remainingCapacity / item.weight;
                fractions[item.originalIndex] = fraction;
                totalProfit += item.value * fraction;
                remainingCapacity = 0;
            }
        }

        System.out.printf("Maximum Profit: %.2f%n", totalProfit);
        System.out.println("Fractions of items taken (original input order): " + Arrays.toString(fractions));
        sc.close();
    }
}
