char = input("Символ: ")
height = int(input("Высота: "))
width = int(input("Ширина: "))

row = 0
while row < height:
    col = 0
    line = ""
    while col < width:
        line += char
        col += 1
    print(line)
    row += 1
