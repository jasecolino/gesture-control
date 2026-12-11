import cv2 as cv

cap = cv.VideoCapture(0)

# create window
cv.namedWindow("Gesture Control")

if not cap.isOpened():
    print("cannot open camera")
    exit()

while True:

    get_frame, frame = cap.read()

    if not get_frame:
        print("cannot receive frame")
        break 

    # set on screen frame size to 480x270
    small_frame = cv.resize(frame, (480, 270))

    # display frame
    cv.imshow("Gesture Control", small_frame)

    if cv.waitKey(1) == ord('|'):
        break

# release captures
cap.release()
cv.destroyAllWindows()
