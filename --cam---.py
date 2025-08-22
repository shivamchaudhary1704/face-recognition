import cv2 as cv
capture=cv.VideoCapture(0)
while True:
    isTrue,Frame = capture.read()
    cv.imshow("video",Frame)
    haarcascade= cv.CascadeClassifier('har_face.xml')
    face=haarcascade.detectMultiScale(Frame,scaleFactor=1.1,minNeighbors=3)
    print("number of face found",len(face))

    for x,y,w,h in face:
        cv.rectangle(Frame,(x,y),(x+w,y+h),(0,255,0),thickness=2)
        cv.imshow('Video', Frame)
    if cv.waitKey(20)& 0xFF==ord("d"):
        break
capture.release()
cv.destroyAllWindows()   
