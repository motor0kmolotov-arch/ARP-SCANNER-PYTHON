from scapy.all import ARP,Ether,srp

def Scan(Target):
    packet = Ether(dst="ff:ff:ff:ff:ff:ff") / ARP(pdst=target_ip)



target_ip = "192.168.1.1/24"

choice = ""

while choice != "exit" or choice != "quit":
    choice.input("| scan | edit | = ")
    if choice == "scan":
        Scan(target_ip)


