import java.net.*;

public class UdpServer {
    public static void main(String[] args) throws Exception {
        DatagramSocket ds = new DatagramSocket(6000);
        byte[] buf = new byte[1024];
        System.out.println("UDP server on port 6000");
        while (true) {
            DatagramPacket req = new DatagramPacket(buf, buf.length);
            ds.receive(req);                                        // no connection set-up
            String msg = new String(req.getData(), 0, req.getLength());
            System.out.println("From " + req.getAddress() + ":" + req.getPort() + " -> " + msg);
            byte[] reply = msg.toUpperCase().getBytes();
            ds.send(new DatagramPacket(reply, reply.length, req.getAddress(), req.getPort()));
        }
    }
}
