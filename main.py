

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
userinput = int(input('Gib hier ein Präfix ein: '))

print(präfix2subnet(userinput))
