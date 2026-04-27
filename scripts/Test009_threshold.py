import cv2
#学习阈值算法
gray=cv2.imread("../docs/yuzhi.jpg", cv2.IMREAD_GRAYSCALE)
#固定阈值55，最大灰度255
ret,thresh=cv2.threshold(gray,55,255,cv2.THRESH_BINARY)
#opencv提供的自适应阈值算法,参数：图片，最大灰度，阈值算法，阈值类型，自适应大小115个像素，自适应常数
adaptive=cv2.adaptiveThreshold(gray,255,cv2.ADAPTIVE_THRESH_MEAN_C,cv2.THRESH_BINARY,115,1)
#大金阈值算法,优点：不需要人为定义阈值
ret1,binary_otsu=cv2.threshold(gray,0,255,cv2.THRESH_BINARY+cv2.THRESH_OTSU)

cv2.imshow("adaptive",adaptive)
cv2.imshow("gray",gray)
cv2.imshow("thresh",thresh)
cv2.imshow("binary_otsu",binary_otsu)
cv2.waitKey()
