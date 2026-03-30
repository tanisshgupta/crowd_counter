import cv2
from ultralytics import YOLO

model = YOLO("yolov8n.pt")

image = cv2.imread("images/crowd.avif")

results = model(image)

people = 0

for r in results:
    for box in r.boxes:
        if int(box.cls[0]) == 0:
            people += 1
            x1, y1, x2, y2 = map(int, box.xyxy[0])
            cv2.rectangle(image,(x1,y1),(x2,y2),(0,255,0),2)

print("Number of People:", people)

cv2.putText(image, f"People Count: {people}",
            (20,50),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,(0,0,255),2)

cv2.imshow("Image Detection", image)
cv2.waitKey(0)
cv2.destroyAllWindows()