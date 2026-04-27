import cv2
print(cv2.getVersionString())#打印版本信息

image = cv2.imread("../docs/planet.jpg")
print(image.shape)#打印图片尺寸

cv2.imshow("Image", image)#显示图片，前者为窗口名
#使图像窗口悬停 而非一闪而过
cv2.waitKey(10000)#括号内空值则永久悬停，填入数字决定悬停时间，按毫秒算，1000ms=1s