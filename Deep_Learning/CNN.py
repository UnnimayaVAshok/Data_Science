"""
Convolutional neural networks
-------------------------------
Used for image classification
eg:cat and dog, with and without mask

steps
----------
1) Feature extraction
2) Classification

import os # list content inside a folder,path joining,also use shutil
from skimage.io import imread # to read image
from skimage.transform import resize # to resize image

model creation using SVM (Support Vector Machine) for image classification

Drawback of y not using ml
----------------------------
form large number of columns by resizing
couldn't get edge feature, thereby occur error

Layers for cnn
---------------------
1) input layer
----------------------------------
convert color image to balck and white or gray scale
by diving pixcel values with 255

2) convolutional layer
---------------------------------------
used different filters(kernel) for feature extraction

by taking dot products of matrix.(cell by cell multiplication followed by addition)

output od convolution layer = feature map

need activation function - relu


3) pooling layer
--------------------------
reducing dimension of feature map

2 types
-------------------
max pool and average pool

converting 4X4 or 8X8 to 2X2

taking max value from a 2X2 matrix from matrix..


16  17  18  21

12  30  16  20          30  21
                ==> 
30  12  15  18          30  18

12  15  17  18


4) flatten
----------------------
form a linear data

5) fully connected layer
-------------------------
activation funcion needed

have hidden layers and output layer


Types of image
-------------------
1) binary image
----------------------------
only 2 pixcels..
black and white
0 = black and 1 = white
have only 1 channel


2) gray scale image
------------------------------
channel means variations

0 - 255 range of pixcel values
only 1 channel

when all pixcels = 0 then black
when all pixcels = 1 then white


3) color images
----------------------------------
only 3 colurs - R G B red,green,blue

have 3 chanells

each color have 0-255 pixcel valuess

red = (255,0,0)
green = (0,255,0)
blue = (0,0,255)
black = (0,0,0)
white = (255,255,255)








"""