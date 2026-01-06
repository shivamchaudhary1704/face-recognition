#cv2 must be preinstalled
import cv2 as cv
import numpy as np
 
img=cv.imread("photo/women2.JPG")
cv.imshow("photo",img)
#resize=cv.resize(img,(500,500),interpolation=cv.INTER_CUBIC)#interarea agar original se chote mai kar rahe hai tho , enlarge ke liyeinter_linear,cubic
#cv.imshow("resize",resize)
gray= cv.cvtColor(img,cv.COLOR_BGR2GRAY)
cv.imshow("img gray",gray)
haarcascade= cv.CascadeClassifier('har_face.xml')
face=haarcascade.detectMultiScale(img,scaleFactor=1.1,minNeighbors=1)
print("number of face found",len(face))

for x,y,w,h in face:
    cv.rectangle(img,(x,y),(x+w,y+h),(0,255,0),thickness=2)

cv.imshow("face found",img)

cv.waitKey(0)


