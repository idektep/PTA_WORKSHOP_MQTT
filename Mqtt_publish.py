import cv2
import numpy as np
import paho.mqtt.client as mqtt # type: ignore

# MQTT Setup
mqtt_broker = "broker.hivemq.com"
mqtt_port = 1883
mqtt_topic = "idt/student/color"

client = mqtt.Client()
client.connect(mqtt_broker, mqtt_port)

cap = cv2.VideoCapture(0)
alert_state = {"red": False, "blue": False, "green": False}

while True:
    ret, frame = cap.read()
    if not ret:
        break

    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)

    # สีแดง
    lower_red = np.array([0, 100, 100])
    upper_red = np.array([10, 255, 255])
    mask_red = cv2.inRange(hsv, lower_red, upper_red)
    red_area = cv2.countNonZero(mask_red)

    if red_area > 5000 and not alert_state["red"]:
        print("red")
        client.publish(mqtt_topic, "red")
        alert_state["red"] = True
    if red_area < 1000:
        alert_state["red"] = False

    # วาดขอบเขตสีแดง
    contours_red, _ = cv2.findContours(mask_red, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    for cnt in contours_red:
        if cv2.contourArea(cnt) > 500:
            x, y, w, h = cv2.boundingRect(cnt)
            cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 0, 255), 2)
            cv2.putText(frame, "Red", (x, y - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 0, 255), 2)
            
    #green
    lower_green = np.array([35, 100, 50])
    upper_green = np.array([85, 255, 255])
    mask_green = cv2.inRange(hsv, lower_green, upper_green)
    green_area = cv2.countNonZero(mask_green)

    if green_area > 5000 and not alert_state["green"]:
        print("green")
        client.publish(mqtt_topic, "green")
        alert_state["green"] = True
    if green_area < 1000:
        alert_state["green"] = False

    # วาดขอบเขตเขียว
    contours_green, _ = cv2.findContours(mask_green, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    for cnt in contours_green:
        if cv2.contourArea(cnt) > 500:
            x, y, w, h = cv2.boundingRect(cnt)
            cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)
            cv2.putText(frame, "green", (x, y - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)
    
    #blue
    lower_blue = np.array([90, 100, 50])
    upper_blue = np.array([130, 255, 255])
    mask_blue = cv2.inRange(hsv, lower_blue, upper_blue) 
    blue_area = cv2.countNonZero(mask_blue)

    if blue_area > 5000 and not alert_state["blue"]:
        print("blue_Nong")
        client.publish(mqtt_topic, "blue")
        alert_state["blue"] = True
    if blue_area < 1000:
        alert_state["blue"] = False

    # วาดขอบเขตเขียว
    contours_blue, _ = cv2.findContours(mask_blue, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    for cnt in contours_blue:
        if cv2.contourArea(cnt) > 500:
            x, y, w, h = cv2.boundingRect(cnt)
            cv2.rectangle(frame, (x, y), (x + w, y + h), (255, 0, 0), 2)
            cv2.putText(frame, "blue", (x, y - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 0, 0), 2)
    
    # แสดงภาพจริง
    cv2.imshow("Color Detection", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()