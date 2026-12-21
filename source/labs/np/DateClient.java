import java.io.*;
import java.net.*;

public class DateClient {
    public static void main(String[] args) throws IOException {
        try (Socket s = new Socket("localhost", 5000);               // socket + connect
             PrintWriter out = new PrintWriter(s.getOutputStream(), true);
             BufferedReader in = new BufferedReader(new InputStreamReader(s.getInputStream()))) {
            out.println(args.length > 0 ? args[0] : "Hello");
            System.out.println("Reply: " + in.readLine());
        }
    }
}
