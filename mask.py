import cv2 as cv
import numpy as np
 

img=cv.imread("photo/cat.jpeg")
cv.imshow("cat",img)

blank=np.zeros(img.shape[:2],dtype="uint8")
cv.imshow("blank",blank)

#rectangle=cv.rectangle(blank.copy(),(100,200),(300,400),255,-1)
#cv.imshow("rectangle",rectangle)
mask=cv.circle(blank.copy(),(img.shape[1]//2,img.shape[0]//2),100,255,-1)
cv.imshow("mask",mask)
masked=cv.bitwise_and(img,img,mask=mask)# yaha pr 2 bar img kyu pass kara hai idk pr kar lio 
cv.imshow("masked img",masked)
cv.waitKey(0)
