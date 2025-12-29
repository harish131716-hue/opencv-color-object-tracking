import cv2 as cv
#img = cv.imread('pics/cats.jpg')
#cv.imshow('cats',img)
def rescaleframe(frame,scale=0.75):
    width=int(frame.shape[1]*scale)
    height=int(frame.shape[0]*scale)
    dimension=(width,height)
    return cv.resize(frame,dimension,interpolation=cv.INTER_AREA)
capture = cv .VideoCapture('videos/dogvid.mp4')
while True:
    isTrue, frame=capture.read()
    frame_resized=rescaleframe(frame,scale=0.2)
    #cv.imshow('Video',frame)
    cv.imshow('vid resized',frame_resized)
    if cv.waitKey(20)& 0xFF==ord('d'):
        break
capture.release()
cv.destroyAllWindows()
cv.waitKey(0)