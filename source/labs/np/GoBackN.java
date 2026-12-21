import java.util.*;

// Go-Back-N ARQ simulation: window size N, frames lost with a fixed pattern.
public class GoBackN {
    public static void main(String[] args) {
        int total = 8, N = 4;
        Set<Integer> lostOnce = new HashSet<>(Arrays.asList(2, 5));  // first transmissions lost
        int base = 0, next = 0;                 // oldest unacknowledged frame, next to send
        int expected = 0;                       // receiver's next in-order frame
        while (base < total) {
            while (next < base + N && next < total) {   // send everything the window allows
                System.out.println("Sender: send frame " + next);
                if (lostOnce.remove(next)) System.out.println("   frame " + next + " LOST");
                else if (next == expected) {
                    System.out.println("   Receiver: frame " + next + " accepted, ACK " + next);
                    expected++;
                } else System.out.println("   Receiver: frame " + next + " out of order, discarded (re-ACK " + (expected - 1) + ")");
                next++;
            }
            if (expected > base) {              // cumulative ACK slides the window
                System.out.println("Sender: ACK up to " + (expected - 1) + ", window base -> " + expected);
                base = expected;
            } else {                            // timeout: go back N
                System.out.println("Sender: TIMEOUT on frame " + base + ", resend from " + base);
                next = base;
            }
        }
        System.out.println("All " + total + " frames delivered.");
    }
}
