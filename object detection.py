from ultralytics import YOLO
import cv2

model = YOLO('yolov9c.pt')

stream = cv2.VideoCapture(0) # webcam device

if not stream.isOpened():
    print("Error: Could not open video stream.")
    exit()

fps = stream.get(cv2.CAP_PROP_FPS)
width = int(stream.get(3))
height = int(stream.get(4))


# specific area of space
roiX1, roiY1 = 200, 100
roiX2, roiY2 = 450, 350

# list of FourCC video codes: https://softron.zendesk.com/hc/en-us/articles/207695697-List-of-FourCC-codes-for-video-codecs
# output = cv2.VideoWriter("stream.mp4",
#             cv2.VideoWriter_fourcc('m', 'p', '4', 'v'),
#             fps=fps, frameSize=(width, height))


while (True):
    ret, frame = stream.read()
    
    if not ret:
        print("Error: Could not read frame.")
        break

    roi = frame[roiY1:roiY2, roiX1:roiX2]

    # frame = cv2.resize(frame, (width, height))
    results = model.predict(source=roi, conf=0.5)
    found = results[0].plot()
    frame[roiY1:roiY2, roiX1:roiX2] = found
    cv2.rectangle(frame, (roiX1, roiY1), (roiX2,roiY2), (255, 0, 0), 2)
    # output.write(frame)
    cv2.imshow("Webcam", frame)
    if cv2.waitKey(1) == ord('q'):
        break

stream.release()
cv2.destroyAllWindows()
