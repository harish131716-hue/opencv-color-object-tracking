import cv2
import os
import numpy as np
image_path=os.path.join('.','pics','crows.jpg')
img=cv2.imread(image_path) 
img_gray=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)
rev,thresh=cv2.threshold(img_gray,127,255,cv2.THRESH_BINARY_INV)
contours,hierarcy=cv2.findContours(thresh,cv2.RETR_TREE,cv2.CHAIN_APPROX_SIMPLE)
for cnt in contours:
    if cv2.contourArea(cnt)>10:
        #cv2.drawContours(img,cnt,-1,(0,0,255),2)
        x1,y1,w,h=cv2.boundingRect(cnt)
        cv2.rectangle(img,(x1,y1),(x1+w,y1+h),(0,255,255),2)
         
cv2.imshow("image",img)
cv2.imshow("thresh",thresh)
cv2.imshow("thresh",thresh)
cv2.waitKey(0)  