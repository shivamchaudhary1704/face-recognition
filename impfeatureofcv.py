import cv2 as cv

img=cv.imread("photo/cat.jpeg")
cv.imshow("cat",img)
 
#convert img to gray scale
gray=cv.cvtColor(img,cv.COLOR_BGR2GRAY)
cv.imshow("gray",gray)

#blur
blur=cv.GaussianBlur(img,(13,13),cv.BORDER_DEFAULT) #here the parameter which is 13,13 is the amout of blur you need in img, the number always must be odd
cv.imshow("blur",blur)

#edge cascade(edge ko dikhana img mai)
canny=cv.Canny(img,125,175) #threashold matlab more defined img hota hai
cv.imshow("edges",canny)

#dilating image- image ki edges pr extra pixel add karna taki wo thoda mota hoke visible ho
dilate=cv.dilate(canny,(3,3),iterations=1) #yaha pr 3,3 jo hai wo define karta hai ki kitna mota karna hai boarder ko 
cv.imshow("dilate",dilate)

#erode- dilated img ke edge ke extra pixels ko kam karna
erode=cv.erode(dilate,(3,3),iterations=1) #kuch cases mai we can not convert the dilated image to the previous 
cv.imshow("eroded",erode)

#resize
resize=cv.resize(img,(500,500),interpolation=cv.INTER_CUBIC)#interarea agar original se chote mai kar rahe hai tho , enlarge ke liyeinter_linear,cubic
cv.imshow("resize",resize)

#cropping 
croped=img[50:200,200:400]
cv.imshow("croped",croped)


cv.waitKey(0)