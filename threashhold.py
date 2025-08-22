import cv2 as cv
import numpy as np
 

img=cv.imread("photo/cat.jpeg")
cv.imshow("cat",img)
gray=cv.cvtColor(img,cv.COLOR_BGR2GRAY)
cv.imshow("gray",gray)

#noraml threasholding
threashold, thresh= cv.threshold(gray,125,255,cv.THRESH_BINARY)#threashold mai 125 store hoga thresh mai img  and agar ham binary ke bad inverse laga dhenge tho fir jahablack hai waha white ayega aur jaha white hai waha balck
cv.imshow("threshold",thresh)
#adaptive threashilding
adaptive=cv.adaptiveThreshold(gray,255,cv.ADAPTIVE_THRESH_GAUSSIAN_C,cv.THRESH_BINARY_INV,11,3)# ye tera saml kerna bana lega fir usme compare karega threshold tho mast pater banega try it
cv.imshow("adptive",adaptive)




cv.waitKey(0)