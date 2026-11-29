import cv2


img1=cv2.imread("lesson 2/lesson22.jpg")
img2=cv2.imread("lesson 2/lesson222.jpg")
sum=cv2.addWeighted(img1,1,img2,1,0)
cv2.imshow("SUMMM!!!",sum)
cv2.waitKey(0)
sub=cv2.subtract(img1,img2)
cv2.imshow("SUB!!!!!!",sub)
cv2.waitKey(0)
multi=cv2.multiply(img1,img2)
cv2.imshow("MUTI!!!!!!",multi)
cv2.waitKey(0)
div=cv2.divide(img1,img2)
cv2.imshow("DIVIDE!!!!!",div)
cv2.waitKey(0)