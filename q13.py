f1 = open(r"C:\Users\hp\Desktop\Python ass\file1.txt")
f2 = open(r"C:\Users\hp\Desktop\Python ass\file2.txt")

lines1 = f1.readlines()
lines2 = f2.readlines()

print("File1 lines:", len(lines1))
print("File2 lines:", len(lines2))
