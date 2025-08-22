import cv2 as cv
import numpy as np
 

img=cv.imread("photo/cat.jpeg")
cv.imshow("cat",img)
gray=cv.cvtColor(img,cv.COLOR_BGR2GRAY)
cv.imshow("gray",gray)

#laplacing -edge ko pencol se draw
lap=cv.Laplacian(gray,cv.CV_64F)
lap=np.uint8(np.absolute(lap))
cv.imshow("lap",lap)

#sobel
sobelx=cv.Sobel(gray,cv.CV_64F,1,0)
sobely=cv.Sobel(gray,cv.CV_64F,0,1)
combine=cv.bitwise_or(sobelx,sobely)
cv.imshow("sobelx",sobelx)
cv.imshow("sobely",sobely)
cv.imshow("sobel-combined",combine)




cv.waitKey(0)

