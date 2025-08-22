import cv2 as cv
import numpy as np
 
blank=np.zeros( (500,500),dtype="uint8")
cv.imshow("blank",blank)


rectangle=cv.rectangle(blank.copy(),(100,200),(300,400),255,-1)
cv.imshow("rectangle",rectangle)
circle=cv.circle(blank.copy(),(200,200),100,255,-1)
cv.imshow("circle",circle)

#bitwise and-- show only the common part
bitwise_and= cv.bitwise_and(rectangle,circle)
cv.imshow("bitwise_and",bitwise_and)

#bitwise  or-function--- cv.bitwise_or-- dono ka union display
#bitwise xor-fuction--- cv.bitwise_xor --non intersecting regons matlab jo dono mai un common hoga wo 
#bitwaise not --functon- cv.bitwaise_not -- invert the img matlab non shaded part ko shade kar denga used on single cant be use to merge 2


cv.waitKey(0)