import cv2 as cv
import numpy as np
import os

people=["shivam","radha"]
DIR=r"E:\Shivam Official\facetrain"
haarcascade= cv.CascadeClassifier('har_face.xml')
features=[]
labels=[]
def create_train():
    for person in people:
        path=os.path.join(DIR, person)
        label=people.index(person)

        for img in os.listdir(path):
            img_path= os.path.join(path,img)
            img_array=cv.imread(img_path)
            gray=cv.cvtColor(img_array,cv.COLOR_BGR2GRAY)
            face_rect= haarcascade.detectMultiScale(gray,scaleFactor=1.1,minNeighbors=4)
            for (x,y,w,h) in face_rect:
                faces_roi=gray[y:y+h,x:x+w]
                features.append(faces_roi)
                labels.append(label)
create_train()
print("-------done traing")

features=np.array(features,dtype="object")
labels=np.array(labels)
#face.LBPHFaceRecognizer_create()
recognizer = cv.face.LBPHFaceRecognizer_create()  
#train the recog
recognizer.train(features,labels)
recognizer.save("face_train.yml")
np.save("features.npy",features)
np.save("labels.npy",labels) 