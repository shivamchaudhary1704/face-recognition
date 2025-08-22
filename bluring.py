import cv2 as cv
import numpy as np

img=cv.imread("photo/cat.jpeg")
cv.imshow("cat",img)

#averaging
average=cv.blur(img,(3,3))#it average the pixel present in that perticular matrix and find the average of them and then set all the pixel to those level
cv.imshow("average",average)

#gaussian 
gaussain=cv.GaussianBlur(img,(3,3),0)#0 is the standard deviation in x direction
cv.imshow("gausblur",gaussain)

#median blur
median=cv.medianBlur(img,3)
cv.imshow("median blur",median)

#bialteral blur
bilateral=cv.bilateralFilter(img,5,15,15)#ye value google se search kar lio agar kabhi kaam pade tho kabhi nahi knolega ye sab tu ik
cv.imshow("biletral",bilateral)
cv.waitKey(0)
