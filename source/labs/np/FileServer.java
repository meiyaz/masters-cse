import java.io.*;
import java.net.*;

public class FileServer {
    public static void main(String[] args) throws IOException {
        try (ServerSocket ss = new ServerSocket(5001); Socket s = ss.accept();
             DataInputStream in = new DataInputStream(s.getInputStream());
             DataOutputStream out = new DataOutputStream(s.getOutputStream())) {
            File f = new File(in.readUTF());                   // client sends the file name
            if (!f.isFile()) { out.writeLong(-1); return; }
            out.writeLong(f.length());                         // size first, then the bytes
            try (FileInputStream fis = new FileInputStream(f)) { fis.transferTo(out); }
            System.out.println("Sent " + f.getName() + " (" + f.length() + " bytes)");
        }
    }
}
