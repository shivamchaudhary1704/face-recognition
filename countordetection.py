import cv2 as cv
import numpy as np
img=cv.imread("photo/cat.jpeg")
cv.imshow("cat",img)

#canny method
canny=cv.Canny(img,125,175)#125,175 are 2 threashold values The lower threshold, which discards edges with intensity gradients below it,The upper threshold, which considers edges with intensity gradients above it to be strong edges 
cv.imshow("canny",canny)

contours, hierarachies = cv.findContours(canny,cv.RETR_LIST,cv.CHAIN_APPROX_SIMPLE)#cv.RETR_LIST tells the number of contours
print('contours found are',len(contours))

gray= cv.cvtColor(img,cv.COLOR_BGR2GRAY)
cv.imshow("gray",gray)
contours, hierarachies = cv.findContours(gray,cv.RETR_LIST,cv.CHAIN_APPROX_SIMPLE)#cv.RETR_LIST tells the number of contours
print('contours found in gray are',len(contours))

#threashold image (balck and white)
ret, thresh =cv.threshold(gray,125,255,cv.THRESH_BINARY)# 125 ke niche ke sare pixel white baki black
cv.imshow("thresh",thresh)
print("ret is ",ret)

#draw contours
blank=np.zeros(img.shape,dtype="uint8" )
cv.imshow("blank",blank)
cv.drawContours(blank,contours,-1, (0,0,255),2)
cv.imshow("conbalck",blank)

cv.waitKey(0)