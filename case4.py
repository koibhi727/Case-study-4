# open file
file = open("cs4.txt", "r")

lines = file.readlines()

# total lines
print("Total lines:", len(lines))

# first 2 lines
print("First 2 lines:")
print(lines[0])
print(lines[1])

# last 2 lines
print("Last 2 lines:")
print(lines[-2])
print(lines[-1])

file.close()


# counting
file = open("cs4.txt", "r")
lines = file.readlines()

info = 0
warning = 0
error = 0

for line in lines:
    if "INFO" in line:
        info += 1
    if "WARNING" in line:
        warning += 1
    if "ERROR" in line:
        error += 1

print("INFO:", info)
print("WARNING:", warning)
print("ERROR:", error)

file.close()


# create new files
file = open("cs4.txt", "r")
lines = file.readlines()

f1 = open("info_logs.txt", "w")
f2 = open("warning_logs.txt", "w")
f3 = open("error_logs.txt", "w")

for line in lines:
    if "INFO" in line:
        f1.write(line)
    if "WARNING" in line:
        f2.write(line)
    if "ERROR" in line:
        f3.write(line)

file.close()
f1.close()
f2.close()
f3.close()

print("Files created")


# search
word = input("Enter word: ")

file = open("cs4.txt", "r")
result = open("search_result.txt", "w")

for line in file:
    if word in line:
        print(line)
        result.write(line)

file.close()
result.close()