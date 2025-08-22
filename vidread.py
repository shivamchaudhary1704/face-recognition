import cv2 as cv
capture=cv.VideoCapture("vid/honey.mp4")
while True:
    isTrue,Frame = capture.read()
    cv.imshow("video",Frame)
    if cv.waitKey(20)& 0xFF==ord("d"):
        break
capture.release()
cv.destroyAllWindows()
