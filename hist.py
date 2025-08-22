import cv2 as cv
import numpy as np
import matplotlib.pyplot as plt
 

img=cv.imread("photo/cat.jpeg")
cv.imshow("cat",img)

gray=cv.cvtColor(img,cv.COLOR_BGR2GRAY)
cv.imshow("gray",gray)


#ploting the graph 
gray_hist=cv.calcHist([gray],[0],None,[256],[0,256])

plt.figure()
plt.show()
#isme loop lagake ye bhi chala salkte hia ki rgb ka graph 


cv.waitKey(0)