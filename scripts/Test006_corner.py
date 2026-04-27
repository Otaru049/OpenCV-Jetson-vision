import cv2
#图像特征的提取
image=cv2.imread("../docs/chatgpt.jpg")
cv2.imshow("image",image)
cv2.waitKey()
#彩色图像转为灰度图
gray=cv2.cvtColor(image,cv2.COLOR_BGR2GRAY)

#使用goodFeaturesToTrack方法获取特征点，最多返回500个点，点的质量优于0.1，特征点之间的距离大于10个像素
corners=cv2.goodFeaturesToTrack(gray,500,0.1,10)

for corner in corners:
    x,y=corner.ravel()
    cv2.circle(image,(int(x),int(y)),4,(255,0,0),-1)
cv2.imshow("corners",image)
cv2.waitKey()