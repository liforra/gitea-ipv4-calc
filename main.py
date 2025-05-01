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
        out = out + f"{octet:b}" + "."
    
    out = out[:len(out)-1]
    return out

def bin2dec(ipaddr:str):
    out = ""
    for octet in ipaddr.split('.'):
        out = out + str(int(octet, 2)) + "."
    out = out[:len(out)-1]
    return out

def detect(inputs:str):
    inarray= list(str(inputs))
    if inarray[0] == "/":
        return präfix2subnet(int(input[1:]))
    if valid_ip(inputs):
        ip = inputs
        subnet = input('Now enter the subnet or prefix for this ip address: ')
        if subnet[0] == "/":
            präfix = subnet
            subnet = präfix2subnet(int(subnet[1:]))
            print(subnet)
            print(ip+präfix)
            
        raise NotImplementedError('oops you found a secret')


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
    return bin2dec(binip)




userinput = input('Gib hier ein Präfix ein: ')

print(detect(userinput))
