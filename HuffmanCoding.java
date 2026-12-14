import java.util.Map;
import java.util.PriorityQueue;
import java.util.Scanner;
import java.util.TreeMap;
import java.util.Comparator;

public class HuffmanCoding {
    static class Node {
        char character;
        int frequency;
        long order;
        Node left;
        Node right;

        Node(char character, int frequency, long order) {
            this.character = character;
            this.frequency = frequency;
            this.order = order;
        }

        Node(Node left, Node right, long order) {
            this.character = '\0';
            this.frequency = left.frequency + right.frequency;
            this.order = order;
            this.left = left;
            this.right = right;
        }

        boolean isLeaf() {
            return left == null && right == null;
        }
    }

    static void createCodes(Node root, StringBuilder path, Map<Character, String> codes) {
        if (root == null) return;

        if (root.isLeaf()) {
            // A single-character input still needs a usable one-bit code.
            codes.put(root.character, path.length() == 0 ? "0" : path.toString());
            return;
        }

        path.append('0');
        createCodes(root.left, path, codes);
        path.deleteCharAt(path.length() - 1);

        path.append('1');
        createCodes(root.right, path, codes);
        path.deleteCharAt(path.length() - 1);
    }

    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        System.out.print("Enter the text to encode: ");
        String message = sc.nextLine();

        if (message.isEmpty()) {
            System.out.println("The input is empty. Enter at least one character.");
            sc.close();
            return;
        }

        // TreeMap keeps the displayed character list in a predictable order.
        Map<Character, Integer> frequency = new TreeMap<>();
        for (char ch : message.toCharArray()) {
            frequency.put(ch, frequency.getOrDefault(ch, 0) + 1);
        }

        long[] nextOrder = {0};
        PriorityQueue<Node> queue = new PriorityQueue<>(
            Comparator.comparingInt((Node node) -> node.frequency)
                      .thenComparingLong(node -> node.order)
        );

        for (Map.Entry<Character, Integer> entry : frequency.entrySet()) {
            queue.add(new Node(entry.getKey(), entry.getValue(), nextOrder[0]++));
        }

        while (queue.size() > 1) {
            Node left = queue.poll();
            Node right = queue.poll();
            queue.add(new Node(left, right, nextOrder[0]++));
        }

        Node root = queue.poll();
        Map<Character, String> codes = new TreeMap<>();
        createCodes(root, new StringBuilder(), codes);

        System.out.println("\nHuffman Codes:");
        for (Map.Entry<Character, String> entry : codes.entrySet()) {
            String label = entry.getKey() == ' ' ? "[space]" : Character.toString(entry.getKey());
            System.out.println(label + " : " + entry.getValue());
        }

        StringBuilder encoded = new StringBuilder();
        for (char ch : message.toCharArray()) {
            encoded.append(codes.get(ch));
        }
        System.out.println("\nEncoded bit string:");
        System.out.println(encoded);
        sc.close();
    }
}
