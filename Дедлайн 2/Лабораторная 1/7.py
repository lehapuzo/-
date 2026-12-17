char = input("Символ: ")
height = int(input("Высота: "))
width = int(input("Ширина: "))

row = 0
while row < height:
    col = 0
    line = ""
    while col < width:
        if row == 0 or row == height - 1 or col == 0 or col == width - 1:
            line += char
        else:
            line += " "
        col += 1
    print(line)
    row += 1
