h = int(input("Enter a number: "))
base = h*2 - 1
line = ""

if h >= 2:
    for i in range(0,h):
        if i != h - 1:
            for j in range(0,base):
                if j - i == h-1:
                    line = line + "*"
                
                elif j + i == h - 1:
                    line = line + "*"

                else:
                    line = line + " "

        else:
            line = ""
            for j in range (0,base):
                line += "*"
        print(line)
        line = ""