import cv2 as cv
import numpy as np
#imp
blank=np.zeros((500,500,3),dtype="uint8")
cv.imshow("blank",blank)

#colouring
#blank[:]=(0,255,0)
#cv.imshow("green",blank)

#rectangle
cv.rectangle(blank,(0,0),(255,255),(0,255,255),thickness=-1)#here the second parameter which is 255,255 can be replaced withblank.shape[1]//2),(blank.shape[0]//2)
cv.imshow("rectangle",blank)

#circle
cv.circle(blank,(0,0),40,(250,0,0),-1)
cv.imshow("circle",blank)

#line
#cv.line(blank,(100,250),(300,400),(0,0,255),thickness=-1)     ### doubt(chal nahi raha open hote hi close)
#cv.imshow("line",blank)

#text
cv.putText(blank,"hello",(0,250),cv.FONT_HERSHEY_TRIPLEX,1.0,(0,0,255),thickness=1)
cv.imshow("text",blank)


cv.waitKey(0)  
