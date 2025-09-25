import cv2
from cvzone.HandTrackingModule import HandDetector
import mouse
import numpy as np
import threading
import time
import math


detector =HandDetector(detectionCon=0.9,maxHands=2)



camera=cv2.VideoCapture(0)
camera.set(3,640)
camera.set(4,480)
framR=100
l_delay=0
click_cooldown1 = 1  # seconds
last_click_time1 = 0

click_cooldown2 = 1  # seconds
last_click_time2 = 0

#def l_clk_delay():
   # global l_delay
   # global l_clk_thread
   # time.sleep(1)
  #  l_delay=0
  #  l_clk_thread=threading.Thread(target=l_clk_delay)


#l_clk_thread=threading.Thread(target=l_clk_delay)



while True:
    success,img=camera.read()
    #img=cv2.flip(img,0)
    #rotated_frame = cv2.rotate(img, cv2.ROTATE_90_CLOCKWISE)
    hands,img=detector.findHands(img,flipType=False)
    cv2.rectangle(img,(framR,framR),(640-framR,480-framR),(0,0,255),2)


    # detecting the hands 
    if hands:
        lmList=hands[0]['lmList']
        ind_x,ind_y=lmList[8][0],lmList[8][1]
        sup_x,sup_y=lmList[12][0],lmList[12][1]
        dupp_x,dupp_y=lmList[4][0],lmList[4][1]
        cv2.circle(img,(ind_x,ind_y),7,(0,255,0),2)
        fingers=detector.fingersUp(hands[0])
        #print(fingers)
        

        # moving mouse
        if fingers[0]==1 and fingers[2]==0 and fingers[1]==1:
            conv_X=int(np.interp(ind_x,(framR,640-framR),(0,1919)))
            conv_y=int(np.interp(ind_y,(framR,480-framR),(0,1079)))
            mouse.move(conv_X,conv_y)



        # mouse left clicking 
        if fingers[0]==1 and fingers[2]==1 and fingers[1]==1:
            if abs(ind_x-sup_x)< 20:
                if time.time() - last_click_time1 > click_cooldown1:
                    mouse.click(button="left")
                    last_click_time1 = time.time()


        # mouse right clicking 
        if fingers[0] == 0 and fingers[2] == 0 and fingers[1] == 1:
            distance = math.hypot(ind_x - dupp_x, ind_y - dupp_y)
            if distance < 40:  # Adjust the threshold if needed
                    if time.time() - last_click_time2 > click_cooldown2:
                        mouse.click(button="right")
                        last_click_time2 = time.time()        
                
                
                #if l_delay ==0:
                   # mouse.click(button="LEFT")
                   # l_delay=1
                   # l_clk_thread.start()

            





    else:
            cv2.putText(img, "No hand shown", (50, 50), cv2.FONT_HERSHEY_SIMPLEX, 
                1, (255, 0, 0), 2)

   



    cv2.imshow("img",img)
    if cv2.waitKey(1)==ord('q'):
        break

camera.release()
cv2.destroyAllWindows()