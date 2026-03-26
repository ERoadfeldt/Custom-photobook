"""
simple image converter for photobook project
========================
By: Ethan Roadfeldt
Date: 3/25/2026
Description:
A quick image converter for my photobook project that will convert all images in the "pictures" directory into PNG format, which is needed for the image library utilized in this project
"""
from PIL import Image
import os
base_directory = "pictures/"
for root, dirs, files in os.walk(base_directory):
    for img in files:
        print(img.split(".")[0])
        photo = Image.open(base_directory + img)
        photo.save(base_directory + img.split(".")[0]+".png")