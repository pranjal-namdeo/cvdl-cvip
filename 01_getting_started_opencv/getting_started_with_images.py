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

boy_img = cv2.imread('./assets/sample_images/boy.jpg', cv2.IMREAD_COLOR)
# addtional utility functions to display image using opencv
cv2.imshow('boy', boy_img)
cv2.namedWindow('boy', cv2.WINDOW_NORMAL)
cv2.waitKey(0)
cv2.destroyWindow('boy')
# cv2.destroyAllWindows()

print(os.getcwd())
# Saving an Image- Write image to disk
cv2.imwrite('./assets/saved_outputs/zero_output.jpg', test_image)