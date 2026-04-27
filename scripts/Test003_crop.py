import cv2
#图像的裁剪
image=cv2.imread("../docs/planet.jpg")
crop = image[90:420,130:470]#裁图格式：[y1:y2,x1:x2]（九十行-420行：130列到470列）
cv2.imshow("crop",crop)
cv2.waitKey()
