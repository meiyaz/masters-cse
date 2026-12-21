import java.io.*;
import java.net.*;
import java.util.*;

public class ChatServer {
    static final List<PrintWriter> clients = Collections.synchronizedList(new ArrayList<>());

    public static void main(String[] args) throws IOException {
        ServerSocket ss = new ServerSocket(7000);
        System.out.println("Chat server on port 7000");
        while (true) {
            Socket s = ss.accept();
            new Thread(() -> handle(s)).start();             // one thread per client
        }
    }
    static void handle(Socket s) {
        try (BufferedReader in = new BufferedReader(new InputStreamReader(s.getInputStream()));
             PrintWriter out = new PrintWriter(s.getOutputStream(), true)) {
            String name = in.readLine();
            clients.add(out);
            broadcast(name + " joined");
            String line;
            while ((line = in.readLine()) != null && !line.equals("bye"))
                broadcast(name + ": " + line);
            clients.remove(out);
            broadcast(name + " left");
        } catch (IOException e) { System.out.println("client error: " + e); }
    }
    static void broadcast(String msg) {
        System.out.println(msg);
        synchronized (clients) { for (PrintWriter w : clients) w.println(msg); }
    }
}
