import java.io.*;
import java.net.*;

public class FileClient {
    public static void main(String[] args) throws IOException {
        try (Socket s = new Socket("localhost", 5001);
             DataOutputStream out = new DataOutputStream(s.getOutputStream());
             DataInputStream in = new DataInputStream(s.getInputStream())) {
            out.writeUTF(args[0]);
            long size = in.readLong();
            if (size < 0) { System.out.println("File not found on server"); return; }
            try (FileOutputStream fos = new FileOutputStream("received_" + args[0])) {
                byte[] buf = new byte[4096]; long left = size; int r;
                while (left > 0 && (r = in.read(buf, 0, (int) Math.min(buf.length, left))) > 0) { fos.write(buf, 0, r); left -= r; }
            }
            System.out.println("Received " + size + " bytes into received_" + args[0]);
        }
    }
}
