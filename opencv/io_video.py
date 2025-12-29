import os
import cv2
videopath=os.path.join('.','videos','dogvid.mp4')
video=cv2.VideoCapture(videopath)
ret=True
while ret:
    ret,frame=video.read()
    cv2.imshow('Video',frame)
    if cv2.waitKey(20)& 0xFF==ord('d'):
        break
capture.release()
cv2.destroyAllWindows()