import cv2
import numpy as np
import matplotlib.pyplot as plt

label_img = cv2.imread('라벨기준.png')
w, h, _ = label_img.shape

# mask initialization
labels = [0, 60, 70, 80, 90, 100]
masks = {label:np.zeros((w,h), dtype=np.uint8) for label in labels}

ellipses = {}
ellipses[0] = {'center': (611,353), 'axes':(107,100)}
ellipses[60] = {'center':(611,387), 'axes':(191,170)}
ellipses[70] = {'center':(611,376), 'axes':(208,184)}
ellipses[80] = {'center':(617,366), 'axes':(231,196)}
ellipses[90] = {'center':(621,359), 'axes':(250,211)}
ellipses[100] = {'center':(615,343), 'axes':(273,230)}

for label in labels:
    cv2.ellipse(
        masks[label],
        center=ellipses[label]['center'],
        axes=ellipses[label]['axes'],
        angle=0,
        startAngle=0,
        endAngle=360,
        color=255,
        thickness=-1
    )
    masks[label] = cv2.bitwise_not(masks[label])
    success = cv2.imwrite(f"masks/mask_{label}.jpg", masks[label])
    if not success:
        print(f"저장 실패: mask_{label}.jpg")