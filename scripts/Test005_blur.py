import cv2
#均值滤波
image=cv2.imread("../docs/zaodian.jpg")
#使用高斯滤波器--高斯内核设为5个像素，西格玛x设为0
gauss=cv2.GaussianBlur(image,(5,5),0)
#使用中值滤波器--内核设为5个像素
median=cv2.medianBlur(image,5)
cv2.imshow("gauss",gauss)
cv2.imshow("median",median)
cv2.imshow("image",image)
cv2.waitKey()