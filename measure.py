import cv2
import argparse

parser = argparse.ArgumentParser()
parser.add_argument('--impath', required=True, help='측정할 이미지 경로')
args = parser.parse_args()

drawing = False
start_point = None
image = None
original_image = None

def mouse_callback(event, x, y, flags, param):
    global drawing, start_point, image, original_image

    if event == cv2.EVENT_LBUTTONDOWN:
        drawing = True
        start_point = (x, y)
    
    elif event == cv2.EVENT_MOUSEMOVE:
        if drawing:
            center = (start_point[0], start_point[1])
            image = original_image.copy()
            axes = (max(abs(x - start_point[0]), 1), max(abs(y - start_point[1]), 1))
            cv2.ellipse(image, center, axes, 0, 0, 360, (0, 255, 0), 2)
            cv2.putText(image, f"Resolution: {original_image.shape[1]} * {original_image.shape[0]}",
                        (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 255), 2)
            cv2.putText(image, f"Center: ({center[0]}, {center[1]})",
                        (10, 60), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 255), 1)
            cv2.putText(image, f"Axes: ({axes[0]*2}, {axes[1]*2})",
                        (10, 85), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 255), 1)
            cv2.imshow('Draw Ellipse', image)
    
    elif event == cv2.EVENT_LBUTTONUP:
        drawing = False
        if start_point is not None:
            center = (start_point[0], start_point[1])
            axes = (max(abs(x - start_point[0]), 1), max(abs(y - start_point[1]), 1))
            cv2.ellipse(image, center, axes, 0, 0, 360, (0, 255, 0), 2)
            cv2.putText(image, f"Resolution: {original_image.shape[1]} * {original_image.shape[0]}",
                        (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 255), 2)
            cv2.putText(image, f"Center: ({center[0]}, {center[1]})",
                        (10, 60), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 255), 1)
            cv2.putText(image, f"Axes: ({axes[0]*2}, {axes[1]*2})",
                        (10, 85), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 255), 1)
            original_image = image.copy()
            cv2.imshow('Draw Ellipse', image)

original_image = cv2.imread(args.impath)
image = original_image.copy()
cv2.namedWindow('Draw Ellipse')
cv2.setMouseCallback('Draw Ellipse', mouse_callback)
cv2.imshow('Draw Ellipse', image)

print("마우스로 드래그해서 타원을 그리세요 ESC로 종료")
while True:
    key = cv2.waitKey(1) & 0xFF
    if key == 27:
        break
    elif key == ord('e'):
        original_image = cv2.imread(args.impath)
        image = original_image.copy()
        cv2.imshow('Draw Ellipse', image)

cv2.destroyAllWindows()
cv2.imwrite('measured.jpg', image)
print("결과 저장: measured.jpg")