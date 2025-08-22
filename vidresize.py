import cv2 as cv

def rescaleframe(Frame,scale=0.75):
    width=int(Frame.shape[1]*scale)
    height=int(Frame.shape[0]*scale)
    dimentions = (width,height)
    return cv.resize(Frame,dimentions,interpolation=cv.INTER_AREA)

capture=cv.VideoCapture("vid/honey.mp4")
while True:
    isTrue,Frame = capture.read()
    
    ref=rescaleframe(Frame)
    cv.imshow("video",ref)
    cv.imshow("vid",Frame)
    if cv.waitKey(20)& 0xFF==ord("d"):
        break
capture.release()
cv.destroyAllWindows()
