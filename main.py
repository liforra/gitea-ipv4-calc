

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
    return outputstr
userinput = int(input('Gib hier ein Präfix ein: '))

print(präfix2subnet(userinput))
