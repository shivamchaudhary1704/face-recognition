import numpy as np
import cv2 as cv

haarcascade= cv.CascadeClassifier('har_face.xml')
people=["shivam","radha"]
# features=np.load("features.npy",allow_pickle=True )
# labels=np.load("labels.npy")

recognizer = cv.face.LBPHFaceRecognizer_create()  
recognizer.read("face_train.yml")


img=cv.imread(r'E:\shivam Official\s.jpeg')
cv.imshow("yoo",img)
gray=cv.cvtColor(img,cv.COLOR_BGR2GRAY)

face_rect= haarcascade.detectMultiScale(gray,1.1,4)

for (x,y,w,h) in face_rect:
    face_roi= gray[y:y+h,x:x+h]
    label, confidence= recognizer.predict(face_roi)
    print(f'label={people[label]}with a confidence of {confidence}')
    cv.putText(img,str(people[label]),(20,20),cv.FONT_HERSHEY_COMPLEX,1.0,(0,255,0),thickness=2)
    cv.rectangle(img,pt1=(x+y),pt2=(x+w,y+h),color=(0,255,0),thickness=2)

cv.imshow('detected face',img)
cv.waitKey(0)