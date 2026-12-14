import java.util.Scanner;

public class NQueens {
    static int N;

    // Check whether a queen can be placed at board[row][col].
    // Queens are placed one row at a time, so only earlier rows need checking.
    static boolean isSafe(int[][] board, int row, int col) {
        for (int i = 0; i < row; i++) {
            if (board[i][col] == 1) return false; // same column
        }

        for (int i = row - 1, j = col - 1; i >= 0 && j >= 0; i--, j--) {
            if (board[i][j] == 1) return false; // upper-left diagonal
        }

        for (int i = row - 1, j = col + 1; i >= 0 && j < N; i--, j++) {
            if (board[i][j] == 1) return false; // upper-right diagonal
        }
        return true;
    }

    static boolean solveNQueens(int[][] board, int row) {
        if (row == N) return true; // all queens have been placed

        for (int col = 0; col < N; col++) {
            if (isSafe(board, row, col)) {
                board[row][col] = 1; // try this position
                if (solveNQueens(board, row + 1)) return true;
                board[row][col] = 0; // backtrack if it does not lead to a solution
            }
        }
        return false;
    }

    static void printBoard(int[][] board) {
        for (int[] row : board) {
            for (int cell : row) System.out.print(cell + " ");
            System.out.println();
        }
    }

    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);

        System.out.print("Enter board size (4 or 8): ");
        N = sc.nextInt();
        if (N != 4 && N != 8) {
            System.out.println("For this practical example, enter 4 or 8.");
            sc.close();
            return;
        }

        System.out.print("Enter the first queen's column in row 1 (1 to " + N + "): ");
        int firstColumn = sc.nextInt() - 1; // convert 1-based input to 0-based index
        if (firstColumn < 0 || firstColumn >= N) {
            System.out.println("Invalid column number.");
            sc.close();
            return;
        }

        int[][] board = new int[N][N];
        board[0][firstColumn] = 1; // the first queen is already placed

        if (solveNQueens(board, 1)) {
            System.out.println("Solution Found:");
            printBoard(board);
        } else {
            System.out.println("No solution exists for this first-queen position.");
            System.out.println("Try another column in the first row.");
        }
        sc.close();
    }
}
