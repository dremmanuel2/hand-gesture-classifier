import cv2
import mediapipe as mp
import time
import numpy as np

cap = cv2.VideoCapture(0)
cap1 = cv2.VideoCapture(r'D:\AI\work\hand1.mp4')
#tort =cv2. imread("1.png")
mpHands = mp.solutions.hands
hands = mpHands.Hands(static_image_mode=False,max_num_hands=2,min_detection_confidence=0.5,min_tracking_confidence=0.5)
mpDraw = mp.solutions.drawing_utils
handLmsStyle = mpDraw.DrawingSpec(color =(0,255,255),thickness=5)  # 点的颜色，大小
handConStyle = mpDraw.DrawingSpec(color =(255,0,0),thickness=5)    # 线的颜色，大小
pTime = 0
cTime = 0
t = 0


while True:
    t=t+1
    if(t%1==0):
        ret, img = cap.read()
        ret1, tu = cap1.read()
        #img = cv2.resize(img,(300,380))
        #tu = cv2.resize(tu, (500, 780))
        if ret:
            imgRGB = cv2.cvtColor(img,cv2.COLOR_BGR2RGB)
            result = hands.process(imgRGB)
            #print(result.multi_hand_landmarks)
            imgHeight = img.shape[0]
            imgWidth = img.shape[1]
            imgHeight1 = tu.shape[0]
            imgWidth1 = tu.shape[1]


            if result.multi_hand_landmarks:
                for handlms in result.multi_hand_landmarks:
                    mpDraw.draw_landmarks(img, handlms,mpHands.HAND_CONNECTIONS, handLmsStyle, handConStyle)
                    mpDraw.draw_landmarks(tu, handlms, mpHands.HAND_CONNECTIONS, handLmsStyle, handConStyle)
                    for i, lm in enumerate(handlms.landmark):
                        xPos = int(lm.x * imgWidth)
                        yPos = int(lm.y * imgHeight)
                        xPos1 = int(lm.x * imgWidth1)
                        yPos1 = int(lm.y * imgHeight1)
                        #cv2.putText(img, str(i),(xPos-25,yPos+5),cv2.FONT_HERSHEY_SIMPLEX,0.4,(0,0,255),1)
                        '''if i == 4:

                            cv2.circle(img,(xPos,yPos),30,(0,0,255),cv2.FILLED)
                            #cv2.circle(tu, (xPos1, yPos1), 30, (0, 0, 255), cv2.FILLED)'''
                        #print(i, xPos, yPos)
                        # if i == 8:
                        #     cv2.circle(img,(xPos,yPos),3,(0,0,255),cv2.FILLED)
                        # print(i, xPos, yPos)
                        # if i == 12:
                        #     cv2.circle(img,(xPos,yPos),3,(0,0,255),cv2.FILLED)
                        # print(i, xPos, yPos)
                        # if i == 16:
                        #     cv2.circle(img,(xPos,yPos),20,(0,0,255),cv2.FILLED)
                        # print(i, xPos, yPos)
                        # if i == 20:
                        #     cv2.circle(img,(xPos,yPos),20,(0,0,255),cv2.FILLED)
                        # print(i, xPos, yPos)

            cTime = time.time()
            fps = 1/(cTime-pTime)
            pTime = cTime
            cv2.putText(img, f"FPS : {int(fps)}", (30, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 3)
            #cv2.putText(tu, f"FPS : {int(fps)}", (30, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 3)
            cv2.namedWindow('img1',cv2.WINDOW_NORMAL)
            tu=cv2.resize(tu,(1360,768))
            cv2.imshow('img', img)
            # cv2.imshow('img1', tu)
        if cv2.waitKey(1) == ord('q'):
            break
        else:
            continue