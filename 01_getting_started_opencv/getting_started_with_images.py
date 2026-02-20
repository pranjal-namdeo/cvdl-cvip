import cv2 
import numpy as np
import os
import matplotlib.pyplot as plt
print(os.getcwd())

import matplotlib
matplotlib.rcParams['figure.figsize'] = (6.0, 6.0)
matplotlib.rcParams['image.cmap'] = 'gray'

# Reading an image

test_image = cv2.imread('./assets/sample_images/number_zero.jpg', cv2.IMREAD_GRAYSCALE)
print(f"Object type: {type(test_image)}, shape : {test_image.shape}, data type: {test_image.dtype}")

print(test_image)

""" print(test_image) shows the pixel intensity values of the image. Each value represents the intensity of a pixel in the grayscale image. The
Intensity: 0 means black and 255 means white. The values in between represent different shades of gray.
"""


# Manipulating pixels

"""since image is a matrix of pixel intensity values: basically a 2D ndarray, I can manipulate these pixel values"""

test_image[0,0] = 255
test_roi = test_image[0:3, 0:4] 
"""
this is a region of interest (ROI) in the image, which is a subset of the image that we want to focus on or manipulate. 
In this case, it selects the first 3 rows and the first 4 columns of the image, creating a 3x4 block of pixels.
"""
test_image[0:3, 0:4] = 255
print('\n\n\n', test_image)


# Display image- dont display the pixel intensity values, but actual image using plt.imshow()
plt.imshow(test_image)
plt.colorbar()

# Addtional utility functions to display image using opencv

# Read the image
boy_img = cv2.imread('./assets/sample_images/boy.jpg', cv2.IMREAD_COLOR)

# display the image using cv2.imshow()
# cv2.imshow('boy', boy_img)

"""cv2.namedWindow will create a window with the specified name and flag. 
cv2.WINDOW_NORMAL allows us to resize the window, which is useful for large images that may not fit on the screen."""

# cv2.namedWindow('boy', cv2.WINDOW_NORMAL)

# wait for the user to press a key- 0 means indefinite time, any other values means wait for milliseconds
# cv2.waitKey(0)
# # destroy the window after key press
# cv2.destroyWindow('boy')
# cv2.destroyAllWindows()

print(os.getcwd())

# Saving an Image- Write image to disk
# cv2.imwrite('./assets/saved_outputs/zero_output.jpg', test_image)

# Color Images

musk = cv2.imread('./assets/sample_images/musk.jpg', cv2.IMREAD_COLOR)
print(f"Object type: {type(musk)}, shape : {musk.shape}") 
# musk.shape is a 3 dimensional array, 3rd dimension is color channels(RGB), for a .png image will have 4 channels(RGBA) A=Alpha

# Image Channels
plt.imshow(musk)