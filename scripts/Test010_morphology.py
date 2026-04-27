import cv2
import numpy as np
#图像的形态学处理之腐蚀和膨胀

#获取灰度图
gray=cv2.imread("../docs/gemini.jpg", cv2.IMREAD_GRAYSCALE)
#获取二值图，阈值200
_,binary=cv2.threshold(gray,200,255,cv2.THRESH_BINARY)
kernel=np.ones([5,5],np.uint8)
#腐蚀白色块
erosion=cv2.erode(binary,kernel)
#膨胀白色块
dialation=cv2.dilate(binary,kernel)

cv2.imshow("dialation",dialation)
cv2.imshow("binary",binary)
cv2.imshow("erosion",erosion)
cv2.waitKey()

