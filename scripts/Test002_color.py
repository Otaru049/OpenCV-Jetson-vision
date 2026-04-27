import cv2

image = cv2.imread("../docs/light.jpg")
#图像的彩色通道--显示上方图片基于BGR三原色的灰度图
cv2.imshow("blue",image[:,:,0])
cv2.imshow("green",image[:,:,1])
cv2.imshow("red",image[:,:,2])
cv2.waitKey()#悬停5s
cv2.destroyWindow("red")#关以上窗口，如果不写关窗代码则按任意键会把所有窗口都关掉
cv2.destroyWindow("blue")
cv2.destroyWindow("green")

#获取灰度图
gray=cv2.cvtColor(image,cv2.COLOR_BGR2GRAY)#灰度图方法
cv2.imshow("gray",gray)
cv2.waitKey()#悬停10s