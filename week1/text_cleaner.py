from re import split


name = input ("Hay nhap ten cua ban: ")
cname = " ".join(name.split()).title()
print(cname)