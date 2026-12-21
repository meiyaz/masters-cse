import java.util.*;

// Simulates an SNMP manager polling an agent's MIB with GET, GETNEXT and SET, and a TRAP.
public class SnmpSim {
    static class Agent {
        // OIDs kept in a sorted map; string order matches OID order for this small MIB
        final TreeMap<String, String> mib = new TreeMap<>();
        final Set<String> writable = Set.of("1.3.6.1.2.1.1.5.0");      // sysName is read-write
        Agent() {
            mib.put("1.3.6.1.2.1.1.1.0", "Linux router 6.1");          // sysDescr
            mib.put("1.3.6.1.2.1.1.3.0", "123456");                    // sysUpTime (ticks)
            mib.put("1.3.6.1.2.1.1.5.0", "edge-router");               // sysName
            mib.put("1.3.6.1.2.1.2.2.1.10.1", "987654");               // ifInOctets.1
            mib.put("1.3.6.1.2.1.2.2.1.16.1", "456789");               // ifOutOctets.1
        }
        String get(String oid) { return mib.getOrDefault(oid, "noSuchObject"); }
        String getNext(String oid) { Map.Entry<String, String> e = mib.higherEntry(oid);
            return e == null ? "endOfMibView" : e.getKey() + " = " + e.getValue(); }
        String set(String oid, String v) {
            if (!writable.contains(oid)) return "notWritable";
            mib.put(oid, v); return "noError"; }
    }
    public static void main(String[] args) {
        Agent agent = new Agent();
        System.out.println("GET sysDescr      -> " + agent.get("1.3.6.1.2.1.1.1.0"));
        System.out.println("GET ifInOctets.1  -> " + agent.get("1.3.6.1.2.1.2.2.1.10.1"));
        System.out.println("GETNEXT 1.3.6.1.2.1.1.3.0 -> " + agent.getNext("1.3.6.1.2.1.1.3.0"));
        System.out.println("SET sysName=core1 -> " + agent.set("1.3.6.1.2.1.1.5.0", "core1")
                           + ", now " + agent.get("1.3.6.1.2.1.1.5.0"));
        System.out.println("SET sysUpTime     -> " + agent.set("1.3.6.1.2.1.1.3.0", "0"));
        System.out.println("Walk of the MIB:");
        String oid = "1"; String r;
        while (!(r = agent.getNext(oid)).equals("endOfMibView")) { System.out.println("  " + r); oid = r.split(" = ")[0]; }
        System.out.println("TRAP from agent -> linkDown on interface 1 (sent to manager on UDP 162)");
    }
}
