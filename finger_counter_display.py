import cv2
import numpy as np
import time 
import math
import os 
from cvzone.HandTrackingModule import HandDetector


import mediapipe as mp

mpHands = mp.solutions.hands
Hands = mpHands.Hands()
mpDraw = mp.solutions.drawing_utils




cap=cv2.VideoCapture(0)
detector=HandDetector(maxHands=1)

#intialization 
ctime=ptime=0
imgsize=300
offset=20
imagelist=[]
 
nid=[4,8,12,16,20]


folderpath="C:\\Users\\sandi\\OneDrive\\Desktop\\finger_no\\FOTO"
mylist=os.listdir(folderpath)

#for extracting the image
for impath in mylist:
    foto=cv2.imread(f'{folderpath}/{impath}')
    imagelist.append(foto)






while True:
    success,img=cap.read()
    converted_image = cv2.cvtColor(img,cv2.COLOR_BGR2RGB) # converting BGR to RGB
    results = Hands.process(converted_image) # Processing Image for Tracking 
    if not success:
       continue
    hands,img=detector.findHands(img)
    


    #putting the image
   # h,w,c=imagelist[1].shape
    # img[0:h,0:w]=imagelist[1]

    #FPS
    ctime=time.time()
    fps = int(1/(ctime-ptime)) if (ctime-ptime) > 0 else 0

    ptime=ctime
    cv2.putText(img, f"FPS: {fps}", (10, 40),
                cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 0, 255), 2)
    
    #main line 
    if hands:
        hand = results.multi_hand_landmarks[0]
        lmlist=[] #landmark list
      
       
       #not kMMING lmlist = hand["lmList"]#retuens 21 nodes id no ,x y values 
        
        if results.multi_hand_landmarks: # Getting Landmark(location) of Hands if Exists 
            for id,lm in enumerate(hand.landmark):
                 h,w,c=img.shape
                 cx,cy=int(lm.x*w),int(lm.y*h)
                 lmlist.append((cx,cy))

        if len(lmlist)!=0:
            fingers=[]
            #thumb
            if lmlist[4][0] > lmlist[3][0]:        
                    fingers.append(1)
            else:
                    fingers.append(0)
            for i in range(1,5):
                #4 fingers
                if lmlist[nid[i]][1] <  lmlist[(nid[i])-2][1]:

                     
                    fingers.append(1)
                else:
                    fingers.append(0)
        x=fingers.count(1)
        cv2.putText(img,str(x),(150,150),cv2.FONT_HERSHEY_PLAIN,12,(0,0,255),12)
        print(fingers)
        
        
        


    
    cv2.imshow("normal",img)
    key=cv2.waitKey(1)
    if key==ord('q'):
        break


cap.release()
cv2.destroyAllWindows()
    

