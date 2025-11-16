import serial
import time
from ultralytics import YOLO
import cv2

# Load YOLO11 model
model = YOLO(r"C:\Users\Jasjyot singh\Desktop\model\yolo11m.pt")
print("Loaded classes:", model.names)

# Arduino Serial Connection (UPDATED BAUD)
arduino = serial.Serial("COM5", 9600, timeout=1)
time.sleep(2)

cap = cv2.VideoCapture(1)

CONF_THRESHOLD = 0.25

BIODEGRADABLE = {
    14,15,16,17,18,19,20,21,22,23,
    46,47,48,49,50,51,52,53,54,55,
    58
}

last_trigger_time = 0
TRIGGER_DELAY = 3

def trigger_servo():
    global last_trigger_time
    now = time.time()

    if now - last_trigger_time < TRIGGER_DELAY:
        return

    try:
        arduino.reset_input_buffer()
        arduino.reset_output_buffer()

        print("⚠️ NON-BIODEGRADABLE detected → Triggering servo...")
        arduino.write(b"TRIGGER\n")

        last_trigger_time = now

    except Exception as e:
        print("Serial error:", e)
        time.sleep(1)
        pass


while True:
    ret, frame = cap.read()
    if not ret:
        continue

    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    results = model(rgb, verbose=False)

    non_bio_found = False

    for r in results:
        for box in r.boxes:
            cls_id = int(box.cls)
            conf = float(box.conf)
            label = model.names.get(cls_id, "UNKNOWN")

            print(f"Class: {cls_id} ({label}), Conf: {conf:.2f}")

            if conf < CONF_THRESHOLD:
                continue

            if cls_id not in BIODEGRADABLE:
                non_bio_found = True

    if non_bio_found:
        trigger_servo()

    annotated = results[0].plot()
    cv2.imshow("Waste Detection", annotated)

    if cv2.waitKey(1) & 0xFF == 27:
        break

cap.release()
cv2.destroyAllWindows()
arduino.close()
