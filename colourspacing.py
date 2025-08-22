import cv2 as cv
import matplotlib.pyplot as plt
img=cv.imread("photo/cat.jpeg")
cv.imshow("cat",img)
#bgr to gray
gray=cv.cvtColor(img,cv.COLOR_BGR2GRAY)
cv.imshow("gray",gray)

#bgr to hsv
hsv=cv.cvtColor(img,cv.COLOR_BGR2HSV)
cv.imshow("hsv",hsv)

#bgr to lab
lab=cv.cvtColor(img,cv.COLOR_BGR2LAB)
cv.imshow("lab",lab)

#ploting #not working
plt.imshow(lab)
plt.show
print("afdfsdt")
#we cvan also fo rgb to bgr and etc however we cant go gray to hsv we first have to go gray to rgb then to hsv
cv.waitKey(0)
