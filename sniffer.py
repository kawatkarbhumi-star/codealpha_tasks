import scapy.all as scapy

def process_packet(packet):
    # Check karenge ki packet me IP layer hai ya nahi
    if packet.haslayer(scapy.IP):
        src_ip = packet[scapy.IP].src  # Data kahan se aaya
        dst_ip = packet[scapy.IP].dst  # Data kahan ja raha hai
        protocol = packet[scapy.IP].proto # Kaunsa protocol hai
        
        print(f"[+] Packet Captured: Source: {src_ip} ----> Destination: {dst_ip} | Protocol: {protocol}")

def start_sniffing():
    print("[*] Starting Basic Network Sniffer...")
    print("[*] Monitoring network traffic... Press Ctrl+C to stop.")
    # Live packets capture karne ke liye
    scapy.sniff(store=False, prn=process_packet)

if __name__ == "__main__":
    start_sniffing()