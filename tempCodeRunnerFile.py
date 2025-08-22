gray= cv.cvtColor(img,cv.COLOR_BGR2GRAY)
# cv.imshow("img gray",gray)
# haarcascade= cv.CascadeClassifier('har_face.xml')
# face=haarcascade.detectMultiScale(img,scaleFactor=1.1,minNeighbors=1)
# print("number of face found",len(face))

# for x,y,w,h in face:
#     cv.rectangle(img,(x,y),(x+y,h+w),(0,255,0),thickness=2)

# cv.imshow("face found",img)