import cv2
import mediapipe as mp
import pyautogui
import time

mp_hands = mp.solutions.hands
hands = mp_hands.Hands(max_num_hands=2)
mp_draw = mp.solutions.drawing_utils

cap = cv2.VideoCapture(0)

last_action_time = 0
cooldown = 2


def fingers_up(handLms):

    fingers = []

    if handLms.landmark[8].y < handLms.landmark[6].y:
        fingers.append(1)
    else:
        fingers.append(0)

    if handLms.landmark[12].y < handLms.landmark[10].y:
        fingers.append(1)
    else:
        fingers.append(0)

    if handLms.landmark[16].y < handLms.landmark[14].y:
        fingers.append(1)
    else:
        fingers.append(0)

    if handLms.landmark[20].y < handLms.landmark[18].y:
        fingers.append(1)
    else:
        fingers.append(0)

    return fingers


while True:

    success, img = cap.read()
    img = cv2.flip(img,1)

    img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    results = hands.process(img_rgb)

    gesture = ""

    if results.multi_hand_landmarks:

        for handLms, handedness in zip(results.multi_hand_landmarks,
                                       results.multi_handedness):

            mp_draw.draw_landmarks(img, handLms, mp_hands.HAND_CONNECTIONS)

            hand_type = handedness.classification[0].label
            fingers = fingers_up(handLms)

            current_time = time.time()

            # INDEX → VOLUME DOWN
            if fingers == [1,0,0,0]:

                gesture = "Volume Down"

                if current_time - last_action_time > cooldown:
                    pyautogui.press("down")
                    last_action_time = current_time

            # OPEN PALM → PLAY / PAUSE
            elif fingers == [1,1,1,1]:

                gesture = "Play / Pause"

                if current_time - last_action_time > cooldown:
                    pyautogui.press("space") # instead of 'k'-->works only for utube, space works universally
                    last_action_time = current_time

            # TWO FINGERS → NEXT VIDEO
            elif fingers == [1,1,0,0]:

                # gesture = "Next Video"
                gesture = "Skip Forward"

                if current_time - last_action_time > cooldown:
                    # pyautogui.hotkey("shift","n")
                    pyautogui.press("right") #pyautogui.press("right")
                    last_action_time = current_time  

            # THUMB UP → VOLUME UP
            thumb_up = False

            if hand_type == "Right":
                thumb_up = handLms.landmark[4].x > handLms.landmark[3].x
            else:
                thumb_up = handLms.landmark[4].x < handLms.landmark[3].x


            if thumb_up and fingers == [0,0,0,0]:

                gesture = "Volume Up"

                if current_time - last_action_time > cooldown:
                    pyautogui.press("up")
                    last_action_time = current_time


    cv2.putText(img, f"Gesture: {gesture}", (20,50),
                cv2.FONT_HERSHEY_SIMPLEX,
                1, (0,255,0), 3)

    cv2.imshow("Gesture Controller Test", img)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()