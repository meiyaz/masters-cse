import java.io.*;
import java.net.*;
import java.util.*;

public class DnsHttp {
    public static void main(String[] args) throws Exception {
        // DNS: resolver lookups through the system resolver
        InetAddress local = InetAddress.getByName("localhost");
        System.out.println("localhost -> " + local.getHostAddress());
        // A simple name server simulation with a lookup table
        Map<String, String> zone = Map.of("www.example.edu", "10.0.0.10", "mail.example.edu", "10.0.0.25");
        for (String q : List.of("www.example.edu", "ftp.example.edu"))
            System.out.println("query " + q + " -> " + zone.getOrDefault(q, "NXDOMAIN"));

        // HTTP: a tiny server and a GET request to it over a TCP socket
        ServerSocket ss = new ServerSocket(8080);
        new Thread(() -> {
            try (Socket s = ss.accept();
                 BufferedReader in = new BufferedReader(new InputStreamReader(s.getInputStream()));
                 PrintWriter out = new PrintWriter(s.getOutputStream())) {
                String req = in.readLine(); String h; while (!(h = in.readLine()).isEmpty()) { }
                String body = "<h1>Hello from " + req.split(" ")[1] + "</h1>";
                out.print("HTTP/1.1 200 OK\r\nContent-Type: text/html\r\nContent-Length: " + body.length() + "\r\n\r\n" + body);
                out.flush();
            } catch (IOException e) { }
        }).start();
        try (Socket c = new Socket("localhost", 8080);
             PrintWriter out = new PrintWriter(c.getOutputStream());
             BufferedReader in = new BufferedReader(new InputStreamReader(c.getInputStream()))) {
            out.print("GET /index.html HTTP/1.1\r\nHost: localhost\r\nConnection: close\r\n\r\n"); out.flush();
            String line; while ((line = in.readLine()) != null) System.out.println("  " + line);
        }
        ss.close();
    }
}
