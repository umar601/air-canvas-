import cv2 as cv 
import numpy as np


def empty(a):
    pass 


def getContours(img):

    contours , hireacrcy = cv.findContours(img,cv.RETR_EXTERNAL,cv.CHAIN_APPROX_NONE)


    for cot in contours:
        area = cv.contourArea(cot)
        # print(area)
        if area>100:
            cv.drawContours(imageContour,cot,-1,(255,0,255),3)
            x,y,w,h = cv.boundingRect(cot)

            # print(x,y,w,h)
            

        
            # cv.rectangle(imageContour,(x,y),(x+w,y+h),(255,255,9),4)
            cv.circle(imageContour,(int(x+w/2),int(y+h/2)),2,(255,0,0),3)

            center =  int(x+w/2),int(y+h/2)
            return center

    return None


cv.namedWindow("trackbar")
cv.resizeWindow("trackbar",640,240)

cv.createTrackbar("huemin","trackbar",0,179,empty)

cv.createTrackbar("huemax","trackbar",179,179,empty)

cv.createTrackbar("satmin","trackbar",155,255,empty)

cv.createTrackbar("satmax","trackbar",255,255,empty)

cv.createTrackbar("valmin","trackbar",70,255,empty)

cv.createTrackbar("valmax","trackbar",255,255,empty)






video = cv.VideoCapture(0)

previous = None

canvas = None

while True:

    success , imageFrame = video.read()

    imageContour = imageFrame.copy()

    if not success :
        break

    if canvas is None:
        canvas = np.zeros_like(imageFrame)


    h , w , c = imageFrame.shape

    width = 140

    # cv.rectangle(imageFrame,(10,10),(width,int(h/4)),(25,255,120),cv.FILLED)

    # cv.rectangle(imageFrame,(width+20,10),(width+160,int(h/4)),(55,25,250),cv.FILLED)

    # cv.rectangle(imageFrame,(width+180,10),(width+320,int(h/4)),(25,225,250),cv.FILLED)

    # cv.rectangle(imageFrame,(width+340,10),(width+460,int(h/4)),(25,25,250),cv.FILLED)


    grey = cv.cvtColor(imageFrame,cv.COLOR_BGR2GRAY)


    hsv = cv.cvtColor(imageFrame,cv.COLOR_BGR2HSV)


    huemin = cv.getTrackbarPos("huemin","trackbar")

    huemax = cv.getTrackbarPos("huemax","trackbar")

    satmin = cv.getTrackbarPos("satmin","trackbar")

    satmax = cv.getTrackbarPos("satmax","trackbar")

    valmin = cv.getTrackbarPos("valmin","trackbar")

    valmax = cv.getTrackbarPos("valmax","trackbar")


    lower = np.array([huemin,satmin,valmin])

    upper = np.array([huemax,satmax,valmax])

    mask = cv.inRange(hsv,lower,upper)

    masked = cv.bitwise_and(imageFrame,imageFrame,mask=mask)



    # maskedGray = cv.cvtColor(masked,cv.COLOR_BGR2GRAY)

    # maskedBlur = cv.GaussianBlur(maskedGray,(7,7),1)

    # maskedcanny = cv.Canny(maskedBlur,150,150)


    current = getContours(mask)


    if current:
        if previous:
             cv.line(canvas,(previous),(current),(255,25,23),3)
        previous=current
    else:
        previous=None

    result = cv.addWeighted(imageFrame, 0, canvas, 1, 0)


    # print(previous,current)

     
    


   

    # previousX=x
    # previousY=y


    cv.imshow("vediow",imageFrame)

    # cv.imshow("masked",masked)

    # cv.imshow("grey",maskedGray)

    # cv.imshow("blur",maskedBlur)

    # cv.imshow("canny",maskedcanny)

    cv.imshow("result",result)

    # cv.imshow("contour",imageContour)



    if cv.waitKey(1) & 0xFF == ord ("q"):
        break;

video.release()
cv.destroyAllWindows()
