import serial
import time

board = serial.Serial("COM11", 460800, timeout=2)

while True:
    line = board.readline().decode("utf_8").strip() 
# board.readline() : waits for one line of data
#decode("utf_8").strip() : turnes bytes into text
    if line:
        print(line)

    for row in range(8) :
        start = row * 8
        end = start + 8
        row_values =  [start:end]
        print(row_values)

#print(len(line.split(","))) : this would show you if it sees all the zones

board.close()
