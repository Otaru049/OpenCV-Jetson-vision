import cv2

#梯度算法：常用来检测边缘
gray=cv2.imread("../docs/chatgpt.jpg", cv2.IMREAD_GRAYSCALE)
#拉普拉斯算子，大致对应图像的二阶导数
laplacian=cv2.Laplacian(gray,cv2.CV_64F)
#canny算法检测边缘,使用梯度区间定义边缘，此处梯度区间是100-200
canny=cv2.Canny(gray,100,200)

cv2.imshow("gray",gray)
cv2.imshow("laplacian",laplacian)
cv2.imshow("canny",canny)
cv2.waitKey()