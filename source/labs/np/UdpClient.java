import java.net.*;

public class UdpClient {
    public static void main(String[] args) throws Exception {
        DatagramSocket ds = new DatagramSocket();
        ds.setSoTimeout(2000);                                       // UDP may lose packets
        byte[] data = (args.length > 0 ? args[0] : "hello udp").getBytes();
        ds.send(new DatagramPacket(data, data.length, InetAddress.getByName("localhost"), 6000));
        byte[] buf = new byte[1024];
        DatagramPacket resp = new DatagramPacket(buf, buf.length);
        ds.receive(resp);
        System.out.println("Reply: " + new String(resp.getData(), 0, resp.getLength()));
        ds.close();
    }
}
