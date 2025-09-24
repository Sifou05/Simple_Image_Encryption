import os
import fin

path = input("Enter the path of the image you want to encrypt: \n")
key = int(input("For the encryption of the image, enter a key: \n"))
#im_path = os.path.dirname()
print("Image Path: \n",path)
print("Encryption Key: \n",key)
with open(path, "rb") as fin:
    im_data = fin.read()
im_data = bytearray(im_data)
for index, values in enumerate(im_data):
        im_data[index] = values ^ key
fin = open(path, "wb")
fin.write(im_data)
fin.close()
print("Encryption Complete...")