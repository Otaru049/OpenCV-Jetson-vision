import cv2
import numpy as np

#模版匹配
image=cv2.imread("../docs/poker.jpg")
print(image.shape)
#转灰度图
gray=cv2.cvtColor(image,cv2.COLOR_BGR2GRAY)
#获取例子大小
template=gray[100:170,445:500]
#例子与灰度图匹配
match=cv2.matchTemplate(gray,template,cv2.TM_CCOEFF_NORMED)
#获取所有匹配度大于等于0.9的点
locations=np.where(match>=0.9)
#将高和宽赋值给新变量
h,w=template.shape[0:2]#shape会打印三个值，取前两个长宽就行
#循环：对每一个点画方框，每个框的两点坐标计算
for p in zip(*locations[::-1]):#反转坐标x和y的顺序
    x1,y1=p[0],p[1]#点1
    x2,y2=x1+w,y1+h#点2
    cv2.rectangle(image,(x1,y1),(x2,y2),(0,255,0),2)#画框

cv2.imshow("match",image)
cv2.waitKey()


