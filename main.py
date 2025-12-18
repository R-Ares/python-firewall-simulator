import random

RED = "\033[31m"
GREEN = "\033[32m"
YELLOW = "\033[33m"
RESET = "\033[0m"

def randomIP():
    return "192.168.1." + str(random.randint(0, 25))

def verifyIp(ip, firewall):
    for ip_fw, status in firewall.items():
       if(ip == ip_fw):
           return status
    return "allow"


def main():
    firewall_blocks = {
     "192.168.1.1": "block",
     "192.168.1.4": "block",
     "192.168.1.12": "block",
     "192.168.1.21": "block",
     "192.168.1.15": "block",
     "192.168.1.9": "block"
    }

    for _ in range(20):
        newIP = randomIP()
        action = verifyIp(newIP, firewall_blocks)
        if(action == "allow"):
            print("%s IP: %s ---> %s%s" % (GREEN, newIP, action, RESET))
        else:
            print("%s IP: %s ---> %s%s" % (RED, newIP, action, RESET))





if __name__ == "__main__":
    main()