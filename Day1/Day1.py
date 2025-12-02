import sys

f = open(sys.argv[1],"r")
contents = f.read()
f.close()
print(contents)
contents = contents.split('\n')

class Rotation:
    def __init__(self, direction, count):
        self.direction = direction
        self.count = count

rotations = []
def setup():
    for line in contents:
        rotations.append(Rotation(line[:1], int(line[1:].strip())))


def partOne():
    currentNumber = 50
    password = 0

    for instruction in rotations:
        if instruction.direction == 'R':
            currentNumber = (currentNumber + instruction.count) % 100
        if instruction.direction == 'L':
            currentNumber = (currentNumber - instruction.count) % 100
        if currentNumber == 0:
            password += 1
    print(password)

def partTwo():
    currentNumber = 50
    password = 0

    for instruction in rotations:
        previous = currentNumber
        remainder = instruction.count % 100
        if instruction.direction == 'R':
            currentNumber = (currentNumber + instruction.count) % 100
            # full rotations 
            password = password + int((instruction.count) / 100)
            # remainder
            if remainder > 0 and previous != 0 and previous + remainder >= 100:
                password += 1
        if instruction.direction == 'L':
            currentNumber = (currentNumber - instruction.count) % 100
            # full rotations 
            password = password + int((instruction.count) / 100)
            # remainder
            if remainder > 0 and previous != 0 and previous - remainder <= 0:
                password += 1
           
        # print('instruction: ' + instruction.direction + ' ' + str(instruction.count) + ' has password count: ' + str(password))
        # print(currentNumber)

    print(password)


setup()
print('---')
partOne()
print('---')
partTwo()
