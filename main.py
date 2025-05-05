import socket

def valid_ip(address):
    try: 
        socket.inet_aton(address)
        return True
    except:
        return False


def dec2bin(ipaddr:str):
    out = ""
    for octet in ipaddr.split('.'):
        octet = int(octet)
        bitsleft = 8-(len(f"{octet:b}"))
        leftzeros = ""
        while bitsleft > 0:
            leftzeros = leftzeros + "0"
            bitsleft = bitsleft -1
        out = out + f"{leftzeros}" + f"{octet:b}" + "."

        # Old implementation, this didnt account for zeros correctly (it didnt fill the bits if it was less then 8
        # out = out + f"{octet:b}" + "."
    
    out = out[:len(out)-1]
    return out

def bin2dec(ipaddr:str):
    out = ""
    for octet in ipaddr.split('.'):
        out = out + str(int(octet, 2)) + "."
    out = out[:len(out)-1]
    return out

def networkid(ipaddr:str, subnet:str):
    ipbin = dec2bin(ipaddr).replace(".", "")
    subbin = dec2bin(subnet).replace(".", "")
    i=0
    networkid = ""
    netid = ""
    for bit in ipbin:
        networkid = networkid + str(int(bit) and int(subbin[i]))
        i = i +1
    for bit in networkid:
        i = i +1
        if(i%8==0):
            netid = netid + (bit+".")
        else:
            netid = netid + bit 
    netid = netid.strip(".")
    networkid = bin2dec(netid)
    return networkid

def detect(inputs:str):
    global isip
    inarray= list(str(inputs))
    if inarray[0] == "/":
        isip = 0
        return präfix2subnet(int(inputs[1:]))
    if valid_ip(inputs):
        isip = 1
        ip = inputs
        subnet = input('Now enter the Subnet Mask or Prefix for this IP Address: ')
        global issubnet
        if subnet[0] == "/":
            issubnet = 0
            präfix = subnet
            subnet = präfix2subnet(int(subnet[1:]))
        elif valid_ip(subnet):
            issubnet = 1
            präfix=dec2bin(subnet).count('1')
            präfix= "/" + str(präfix)
        print(f"Subnet Mask: {subnet}")
        print(f"IP Address: {ip+präfix}")
        print(f"Network Address: {networkid(ip, subnet)}")


def präfix2subnet(präfix:int):
    output = ""
    i = 0
    origpräfix = präfix
    while(präfix != 0):
        output = output + "1"
        präfix = int(präfix)-1
    zeros= 32-origpräfix
    while(zeros != 0):
        output = output + "0" 
        zeros = zeros -1
    output=list(output)
    i = 0
    outputstr = ""
    for bit in output:
        i = i +1
        if(i%8==0):
            outputstr = outputstr + (bit+".")
        else:
            outputstr = outputstr + bit      
    binip= outputstr[:len(outputstr)-1]
    mask = bin2dec(binip)
    if  isip:
        return mask
    else:
        print(f"Subnet Mask: {mask}") 




userinput = input('Please enter an IP Address or a Prefix: ')

detect(userinput)

