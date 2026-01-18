import cv2
import os

img=cv2.imread('C:/Users/shuvo/OneDrive/Documents/Aurin - Home/Python classes/practice/Open CV/images/why-sky-blue-2db86ae.jpg', cv2.IMREAD_COLOR)
cv2.imshow('Sky Image', img)
cv2.waitKey(0)

img2=cv2.imread('C:/Users/shuvo/OneDrive/Documents/Aurin - Home/Python classes/practice/Open CV/images/why-sky-blue-2db86ae.jpg', 0)
cv2.imshow('Sky Image Grayscale', img2)
cv2.waitKey(0)

path='C:/Users/shuvo/OneDrive/Documents/Aurin - Home/Python classes/practice/Open CV/images'
os.chdir(path)
cv2.imwrite('sky.jpg', img2)

B,G,R=cv2.split(img)
cv2.imshow('Sky Image Blue', B)
cv2.waitKey(0)
cv2.imshow('Sky Image Green', G)
cv2.waitKey(0)
cv2.imshow('Sky Image Red', R)
cv2.waitKey(0)

img_resized=cv2.resize(img, (400,200))
cv2.imshow('Sky Image Resized', img_resized)
cv2.waitKey(0)

img3=cv2.imread('C:/Users/shuvo/OneDrive/Documents/Aurin - Home/Python classes/practice/Open CV/images/grass.jpg', 1)
img3=cv2.resize(img3, (400,200))
cv2.imshow('Grass Image Resized', img3)
cv2.waitKey(0)

weighted_sum=cv2.addWeighted(img_resized, 0.5, img3, 0.4, 0)
cv2.imshow('Weighted Sum Image (Grass and Sky) Resized', weighted_sum)
cv2.waitKey(0)

print(img3)