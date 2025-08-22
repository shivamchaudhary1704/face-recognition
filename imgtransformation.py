import cv2 as cv
import numpy as np

img=cv.imread("photo/cat.jpeg")
cv.imshow("img",img)

#imgae translation

def translate (img,x,y):
    transMat= np.float32([[1,0,x],[0,1,x]])
    dimentions=(img.shape[1],img.shape[0])
    return cv.warpAffine(img,transMat,dimentions)

translated = translate(img,100,20)
cv.imshow("translated",translated)

#rotation

def rotate(img,angle,rotpoint=None):
    (height,width)= img.shape[:2]

    if rotpoint is None:
        rotpoint= (width//2, height//2)

    rotMat=cv.getRotationMatrix2D(rotpoint,angle,1.0)
    dimentions=(width,height)
    return cv.warpAffine(img,rotMat,dimentions)

rotated=rotate(img,20)# ye 20 angle of rotation hai
cv.imshow("rotate",rotated)#jo img aayegi usme corners cut jayenge tho agar ham isko dubara rotate karenge tho fir wo corner kare img se firse corner kar jayenge 

#resize
resize=cv.resize(img,(500,500),interpolation=cv.INTER_CUBIC)
cv.imshow("resized",resize)

#flipping
flip=cv.flip(img,0) #0 se ulta 1se mirror image -1se dono 
cv.imshow("flip",flip)

#croping
#crop=img[200:300,300:400] ye crop wala chal nahi raha isme bhudi waste nahi karni aage bhado 
#cv.imshow("croped",crop)

cv.waitKey(0)