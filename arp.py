from main import scapy
abc=ArpSpoofer( '192.168.1.130' , '192.168.1.1', 'eth0')
abc.get_mac('192.168.1.130')
abc.run()

