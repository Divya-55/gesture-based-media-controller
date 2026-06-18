import cv2
import mediapipe as mp

mp_hands = mp.solutions.hands
hands = mp_hands.Hands(max_num_hands=2)
mp_draw = mp.solutions.drawing_utils

cap = cv2.VideoCapture(0)

def fingers_up(handLms):

    fingers = []

    if handLms.landmark[4].y < handLms.landmark[3].y:
        fingers.append(1)
    else:
        fingers.append(0)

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

    text = ""

    if results.multi_hand_landmarks:

        for handLms in results.multi_hand_landmarks:

            mp_draw.draw_landmarks(img, handLms, mp_hands.HAND_CONNECTIONS)

            fingers = fingers_up(handLms)

            text = str(fingers)

    cv2.putText(img, text, (20,50),
                cv2.FONT_HERSHEY_SIMPLEX,
                1, (0,255,0), 3)

    cv2.imshow("Debug Fingers", img)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()






































# import cv2
# import mediapipe as mp

# mp_hands = mp.solutions.hands
# hands = mp_hands.Hands()
# mp_draw = mp.solutions.drawing_utils

# cap = cv2.VideoCapture(0)

# while True:

#     success, img = cap.read()
#     img = cv2.flip(img,1)

#     img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
#     results = hands.process(img_rgb)

#     if results.multi_hand_landmarks:

#         for handLms in results.multi_hand_landmarks:

#             mp_draw.draw_landmarks(img, handLms, mp_hands.HAND_CONNECTIONS)

#             for id, lm in enumerate(handLms.landmark):

#                 h, w, c = img.shape
#                 cx, cy = int(lm.x * w), int(lm.y * h)

#                 print("Landmark", id, ":", cx, cy)

#     cv2.imshow("Landmark Detector", img)

#     if cv2.waitKey(1) & 0xFF == ord('q'):
#         break

# cap.release()
# cv2.destroyAllWindows()