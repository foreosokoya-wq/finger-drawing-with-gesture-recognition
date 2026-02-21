import cv2
import mediapipe as mp
import numpy as np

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


frame_width = 640
frame_height = 480
draw_cooldown = 0
DRAW_COOLDOWN_FRAMES = 3
lastdetected_mode = "IDLE"
confirmed_mode = "IDLE"
mode_counter = 0
MODE_ACTIVATION_FRAMES = 4
draw_counter = 0
DRAW_ACTIVATION_FRAMES = 5
hand_detector = mp.solutions.hands.Hands(static_image_mode=False, max_num_hands=1, min_detection_confidence=0.7, min_tracking_confidence = 0.7)
canvas = np.zeros((frame_height, frame_width, 3), dtype=np.uint8)
smooth_x = None
smooth_y = None
alpha = 0.5
previous_point = None


webcam = cv2.VideoCapture(0)
while True:
    ret, frame = webcam.read()
    for f in frame:
        frame_h = frame.shape[0]
        frame_w = frame.shape[1]
    #print(frame_h, frame_w)
    frame = cv2.flip(frame, 1)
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
            index_tip = hand.landmark[mp.solutions.hands.HandLandmark.INDEX_FINGER_TIP] #hand.landmark[8]
            middle_tip = hand.landmark[mp.solutions.hands.HandLandmark.MIDDLE_FINGER_TIP] #hand.landmark[12]
            ring_tip = hand.landmark[mp.solutions.hands.HandLandmark.RING_FINGER_TIP] #hand.landmark[16]
            pinky_tip = hand.landmark[mp.solutions.hands.HandLandmark.PINKY_TIP] #hand.landmark[20]

            index_tip_x = int(index_tip.x * frame_width)
            index_tip_y = int(index_tip.y * frame_height)
            middle_tip_x = int(middle_tip.x * frame_width)
            middle_tip_y = int(middle_tip.y * frame_height)
            ring_tip_y = int(ring_tip.y * frame_height)
            pinky_tip_y = int(pinky_tip.y * frame_height)

            index_base = hand.landmark[5]
            middle_base = hand.landmark[9]
            ring_base = hand.landmark[13]
            pinky_base = hand.landmark[17]

            #index_base_x = int(index_base.x * frame_width)
            index_base_y = int(index_base.y * frame_height)
            middle_base_y = int(middle_base.y * frame_height)
            ring_base_y = int(ring_base.y * frame_height)
            pinky_base_y = int(pinky_base.y * frame_height)
            

            index_up = index_tip_y < index_base_y
            middle_up = middle_tip_y < middle_base_y
            ring_up = ring_tip_y < ring_base_y
            pinky_up = pinky_tip_y < pinky_base_y

        
            if smooth_x is None:
                smooth_x = index_tip_x
                smooth_y = index_tip_y
                
                
            else:
                smooth_x = int(smooth_x + alpha * (index_tip_x - smooth_x)) 
                smooth_y = int(smooth_y + alpha * (index_tip_y - smooth_y)) 
            current_point = smooth_x, smooth_y
            
            #Defining drawing and erasing gestures
            if index_up == True and middle_up == False and ring_up == False and pinky_up == False:
                draw_counter += 1
                if draw_counter > DRAW_ACTIVATION_FRAMES:
                    mode = "DRAW"
                else:
                    mode = "IDLE"
            
            elif index_up == True and middle_up == True and ring_up == False and pinky_up == False:
                mode = "ERASE"

            else:
                mode = "IDLE"

            if mode == lastdetected_mode:
                mode_counter += 1
            else: mode_counter = 0

            if mode_counter > MODE_ACTIVATION_FRAMES:
                confirmed_mode = lastdetected_mode
            lastdetected_mode = mode

            if confirmed_mode != "DRAW":
                previous_point = None
                draw_cooldown = DRAW_COOLDOWN_FRAMES

            if confirmed_mode == "DRAW" and draw_cooldown == 0:
                if previous_point is not None:
                    cv2.putText(frame, str(current_point), (20, 20), 3, 1, (0,0, 255), 1)
                    cv2.line(canvas, previous_point, current_point,(0, 0, 255), 5)
                previous_point = current_point

            else:
                previous_point = None

            #if confirmed_mode == "COLOR":
                #cv2.lin
            if confirmed_mode == "ERASE":
                cv2.putText(frame, str(current_point), (20, 20), 3, 1, (255, 255, 0), 1)
                cv2.circle(canvas, current_point, 30, (0, 0, 0), -1)
                previous_point = None
 
            if confirmed_mode == "IDLE":
                previous_point = None
            
            if draw_cooldown > 0:
                draw_cooldown -= 1
            #cv2.circle(frame, (x, y), 10, (255, 0, 0), -1)
    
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
    final_image = cv2.add(frame, canvas) #frame + canvas
    cv2.imshow("WEBCAM", final_image)
    
    if cv2.waitKey(40) & 0xFF == ord('q'):
        break
print(frame.shape)      
webcam.release()   
cv2.destroyAllWindows()    
