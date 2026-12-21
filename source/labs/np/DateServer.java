import java.io.*;
import java.net.*;
import java.util.Date;

public class DateServer {
    public static void main(String[] args) throws IOException {
        try (ServerSocket ss = new ServerSocket(5000)) {          // socket + bind + listen
            System.out.println("Server waiting on port 5000");
            while (true) {
                try (Socket s = ss.accept();                       // accept a client
                     BufferedReader in = new BufferedReader(new InputStreamReader(s.getInputStream()));
                     PrintWriter out = new PrintWriter(s.getOutputStream(), true)) {
                    String msg = in.readLine();
                    System.out.println("Client says: " + msg);
                    out.println("ECHO: " + msg + " | server time: " + new Date());
                }
            }
        }
    }
}
