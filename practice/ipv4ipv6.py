ip = str("192.168.0.1")
ip2 =  str("2001:0d8:85a3:0000:0000:8a2e:0370:7334")

def checkIPV4IPV6(ip):
    if ip.find(".") != -1 and ip.count(".") == 3:
        #print("Proceed with ip4 verification")
        ip = ip.split(".")
        ipv4flg = 0
        for item in ip:
            if int(item)>=0 and int(item)<=255:
                ipv4flg = 1
            else:
                ipv4flg = 0
                break
        if ipv4flg == 1:
            print("IPV4")
        else:
            print("Invalid IPV4")
    elif ip.find(":") and ip.count(":") == 7:
        #print("Proceed with ip6 verification")
        ip = ip.split(":")
        ipv6flg = 0
        for item in ip:
            if len(item)==4 and item.isalnum():
                ipv6flg = 1
            else:
                ipv6flg = 0
                break
        if ipv6flg == 1:
            print("IPV6")
        else:
            print("Invalid IPV6")
    else:
        print("IP format is invalid")

checkIPV4IPV6(ip2)