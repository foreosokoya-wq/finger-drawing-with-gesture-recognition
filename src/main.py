import cv2
import mediapipe as mp

"""
mouse_x = 0
mouse_y = 0
def on_mouse_event(event, x, y, flags, params):
    global mouse_x, mouse_y
    if event == cv2.EVENT_MOUSEMOVE:
        mouse_y = y
        mouse_x = x
cv2.namedWindow("WEBCAM")
cv2.setMouseCallback("WEBCAM", on_mouse_event)       
#speed = 5 
"""
frame_height = 640
frame_width = 480
hand_detector = mp.solutions.hands.Hands(static_image_mode=False, max_num_hands=2, min_detection_confidence=0.7, min_tracking_confidence = 0.7)

webcam = cv2.VideoCapture(0)
while True:
    ret, frame = webcam.read()
    frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    result = hand_detector.process(frame_rgb)
    if result.multi_hand_landmarks is not None:
        for hand in result.multi_hand_landmarks:
            landmarks = hand.landmark
            """
            for landmark in landmarks:
                x_pixel = landmark.x * frame_width
                y_pixel = landmark.y * frame_height
                
                #mp.drawing.draw_landmarks(frame, hand, mp.solutions.hands.HAND_CONNECTIONS)
                cv2.circle(frame, (int(x_pixel), int(y_pixel)), 5, (0, 255, 0), -1)
             """
            mp.solutions.drawing_utils.draw_landmarks(frame, hand, mp.solutions.hands.HAND_CONNECTIONS)   
            index_tip = hand.landmark[mp.solutions.hands.HandLandmark.INDEX_FINGER_TIP]
            x = int(index_tip.x * frame_width)
            y = int(index_tip.y * frame_height)
            
            cv2.circle(frame, (x, y), 10, (255, 0, 0), -1)
    
    """
    ctr_y1 = frame.shape[0]
    ctr_x1 = frame.shape[1]
    ctr_y = int(ctr_y1/2)    
    ctr_x = int(ctr_x1/2)
    x = random.randint(0,ctr_x1)
    y = random.randint(0,ctr_y1)    
    x = x + speed
    y = y + speed
    if x > ctr_x1 or y > ctr_y1:
        x, y = 0
    """    
    #print(ctr_x, ctr_y)
    #text = f"x:{mouse_x}, y:{mouse_y}"

    #cv2.circle(frame, (0,0), 100, (255, 0, 0), 4, 2)
    #cv2.putText(frame, text, (20, 20), cv2.FONT_HERSHEY_COMPLEX, 0.5, (0, 255, 255), 1)
    if ret == False:
        continue
    cv2.imshow("WEBCAM", frame)
    
    if cv2.waitKey(40) & 0xFF == ord('q'):
        break
print(frame.shape)      
webcam.release()   
cv2.destroyAllWindows()    
