import java.util.*;

public class Routing {
    static final int INF = 999;
    static final String[] NAME = {"A", "B", "C", "D", "E"};
    static final int[][] COST = {          // link costs, INF = no direct link
        {0, 2, 5, 1, INF},
        {2, 0, 3, 2, INF},
        {5, 3, 0, 3, 1},
        {1, 2, 3, 0, 1},
        {INF, INF, 1, 1, 0}};

    public static void main(String[] args) {
        int n = COST.length;
        // ---- Distance vector (Bellman-Ford): each router repeatedly uses neighbours' vectors
        int[][] d = new int[n][n], hop = new int[n][n];
        for (int i = 0; i < n; i++) for (int j = 0; j < n; j++) { d[i][j] = COST[i][j]; hop[i][j] = COST[i][j] < INF ? j : -1; }
        boolean changed = true; int rounds = 0;
        while (changed) {
            changed = false; rounds++;
            for (int i = 0; i < n; i++)
                for (int v = 0; v < n; v++) {            // v is a neighbour of i
                    if (v == i || COST[i][v] >= INF) continue;
                    for (int j = 0; j < n; j++)
                        if (COST[i][v] + d[v][j] < d[i][j]) { d[i][j] = COST[i][v] + d[v][j]; hop[i][j] = v; changed = true; }
                }
        }
        System.out.println("Distance vector converged after " + rounds + " rounds");
        System.out.println("Routing table of A (destination, cost, next hop):");
        for (int j = 0; j < n; j++) System.out.println("  " + NAME[j] + "  " + d[0][j] + "  " + (j == 0 ? "-" : NAME[hop[0][j]]));

        // ---- Link state: A knows the whole topology and runs Dijkstra
        int src = 0; int[] dist = new int[n], prev = new int[n]; boolean[] done = new boolean[n];
        Arrays.fill(dist, INF); Arrays.fill(prev, -1); dist[src] = 0;
        for (int k = 0; k < n; k++) {
            int u = -1;
            for (int i = 0; i < n; i++) if (!done[i] && (u == -1 || dist[i] < dist[u])) u = i;
            done[u] = true;
            for (int v = 0; v < n; v++)
                if (COST[u][v] < INF && dist[u] + COST[u][v] < dist[v]) { dist[v] = dist[u] + COST[u][v]; prev[v] = u; }
        }
        System.out.println("Link state (Dijkstra) from A: destination, cost, path");
        for (int j = 0; j < n; j++) {
            Deque<String> path = new ArrayDeque<>();
            for (int x = j; x != -1; x = prev[x]) path.addFirst(NAME[x]);
            System.out.println("  " + NAME[j] + "  " + dist[j] + "  " + String.join("-", path));
        }
    }
}
