import java.io.*;
import java.net.*;

public class ChatClient {
    public static void main(String[] args) throws IOException {
        Socket s = new Socket("localhost", 7000);
        BufferedReader in = new BufferedReader(new InputStreamReader(s.getInputStream()));
        PrintWriter out = new PrintWriter(s.getOutputStream(), true);
        new Thread(() -> {                                     // print messages from others
            try { String m; while ((m = in.readLine()) != null) System.out.println(m); }
            catch (IOException e) { }
        }).start();
        BufferedReader kb = new BufferedReader(new InputStreamReader(System.in));
        System.out.print("Your name: ");
        String line;
        while ((line = kb.readLine()) != null) {             // first line is the name
            out.println(line);
            if (line.equals("bye")) break;
        }
        s.close();
    }
}
