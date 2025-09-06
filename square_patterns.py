import cv2
import numpy as np

img = cv2.imread("bilateral.jpg")

start_tl = (100, 100)
start_br = (500, 500)

for i in range(15):
    offset = i * 30
    tl = (start_tl[0] + offset, start_tl[1] + offset)
    br = (start_br[0] - offset, start_br[1] - offset)
    colour = (210 - i*10, 0, 200 - i*10) 
    thickness = 2
    cv2.rectangle(img, tl, br, colour, thickness)
    cv2.imshow("Square Patterns", img)
    cv2.waitKey(0)
 
cv2.waitKey(0)
cv2.destroyAllWindows()