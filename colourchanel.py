import cv2 as cv
import numpy as np
 
img=cv.imread("photo/cat.jpeg")
blank=np.zeros(img.shape[:2],dtype="uint8")

cv.imshow("cat",img)
b,g,r=cv.split(img)
cv.imshow("blue",b)
cv.imshow("green",g)
cv.imshow("red",r)

#merging all blue green and red colour
blue=cv.merge([b,blank,blank])
cv.imshow("blue",blue)
green=cv.merge([blank,g,blank])
cv.imshow("green",green)
red=cv.merge([blank,blank,r])
cv.imshow("red",red)

merged=cv.merge([b,g,r])
cv.imshow("merged",merged)
cv.waitKey(0)