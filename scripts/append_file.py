#!/usr/bin/python3


lines=["firstline\n", "secondline\n","thirdline\n"]
with open("example.txt", "a") as f:
     f.writelines(lines)




