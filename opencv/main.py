import cv2
from PIL import Image

cap=cv2.VideoCapture(0)
from util import get_limits
yellow=[255,0,0]#yellow


while True:
    ret,frame=cap.read()
    hsvimage=cv2.cvtColor(frame,cv2.COLOR_BGR2HSV)
    lowerlimt,upperlimit=get_limits(color=yellow)
    mask=cv2.inRange(hsvimage,lowerlimt,upperlimit)
    mask_=Image.fromarray(mask)
    bbox=mask_.getbbox()
    if bbox is not None:
        x1,y1,x2,y2=bbox
        frame = cv2.rectangle(frame,(x1,y1),(x2,y2),(0,255,0),10)
    cv2.imshow('frame',frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break 
cap.release()
cv2.destroyAllWindows()
