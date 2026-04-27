import cv2
import numpy as np

#使用numpy创建黑色画布,格式300x300
image=np.zeros([300,300,3],dtype=np.uint8)
#在画布上划线----起点：（0，100）终点（250，100）颜色：（255，0，0）线宽：2
cv2.line(image,(0,100),(300,100),(255,0,0),2)
#在画布上画矩形----左上角点：（100，100）右下角点：（200，200）颜色：（0，255，0）线宽：2
cv2.rectangle(image,(100,100),(200,200),(0,255,0),2)
cv2.circle(image,(150,100),30,(0,0,255),3)
cv2.putText(image,"Hello World:P",(50,250),0,1,(255,255,255),2,1)

cv2.imshow("black",image)
cv2.waitKey()