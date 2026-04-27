import cv2
import os
from datetime import datetime

# 抑制 macOS 摄像头弃用警告
os.environ['OPENCV_LOG_LEVEL'] = 'ERROR'

#调用人脸检测方法（harr特征），加载预先训练好的人脸检测模型文件
face_cascade=cv2.CascadeClassifier('docs/haarcascade_frontalface_default.xml')
#调用摄像头
capture=cv2.VideoCapture(0)

while True:#创建一个无限循环，让程序持续不断地处理摄像头的每一帧画面
    ret,frame=capture.read()#ret返回true or false
    if not ret:
        break
    gray=cv2.cvtColor(frame,cv2.COLOR_BGR2GRAY)#灰度处理
    faces=face_cascade.detectMultiScale(gray,1.3,5)

    colors = [(255, 0, 0), (0, 255, 0), (0, 0, 255), (255, 255, 0)]#定义四种BGR格式的颜色
    for i, (x, y, w, h) in enumerate(faces):
        color = colors[i % len(colors)]
        cv2.rectangle(frame, (x, y), (x + w, y + h), color, 2)
    # 在画面上显示检测到的人脸数量
    cv2.putText(frame, f"Faces: {len(faces)}", (10, 30),
    cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)

    cv2.imshow("frame",frame)
    key=cv2.waitKey(1)
    if key==27:#ASCII码是27 对应esc键
        break
    elif key==ord('s'):
        filename=f"capture_{datetime.now().strftime('%Y%m%d_%H%M%S')}.jpg"
        cv2.imwrite(filename,frame)
        print(f"{filename}已保存")

capture.release()
