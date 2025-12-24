from ultralytics import YOLO  # type: ignore
import cv2
import pyautogui
import keyboard
import numpy as np
import torch
import time
import math
import sys
import os
from typing import List, Tuple, Any

# League of Legends Mid Lane Farming Bot
# This bot is trained exclusively for farming minions in the mid lane
# Using it in other lanes or situations may result in unexpected behavior

model = YOLO("best.pt")
pyautogui.FAILSAFE = True
def distance(position1: Tuple[int, int], position2: Tuple[int, int]) -> float:
    dx = position1[0] - position2[0]
    dy = position1[1] - position2[1]
    return math.sqrt((dx)*(dx) + (dy)*(dy))

def priority_queue_minion(centers: List[Tuple[int, int]], champ_pos: Tuple[int, int]) -> List[Tuple[float, Tuple[int, int]]]:
    pqueue: List[Tuple[float, Tuple[int, int]]] = []
    for c in centers:
        dist = distance(c, champ_pos)
        if c[0] < champ_pos[0] or dist < 210:
            pyautogui.click(button = "right", x = 506, y = 728, clicks = 1)
            time.sleep(0.3)
            level_up()
        else:
            pqueue.append((dist, c))
    return sorted(pqueue, key=lambda x: x[0])

def level_up() -> None:
    print("Level up")
    skill_queue = ["k", "l", "m", "n"]
    for s in skill_queue:
        skill_to_level_up = s
        keyboard.press(skill_to_level_up)
        time.sleep(0.05)
        keyboard.release(skill_to_level_up)

def skill() -> None:
    keyboard.press("q")
    time.sleep(0.05)
    keyboard.release("q")

def attacks(centers: List[Any]) -> None:
    if not centers:
        return
    print("Attacking")
    minion_to_attack = centers[0][1]
    pyautogui.moveTo(minion_to_attack[0], minion_to_attack[1], duration = 0)
    skill()
    pyautogui.click(button = "right", x = minion_to_attack[0], y = minion_to_attack[1], clicks = 1)
    time.sleep(0.2)

def Triggered() -> None:
    print("Triggered")
    pyautogui.click(button = "right", x = 422, y = 769, clicks = 2, interval = 0.8)
    print("Going back")
    pyautogui.click(button = "right", x = 1061, y = 359, clicks = 1)

def find_center(box: List[float]) -> Tuple[int, int]:
    return ((int(box[0])+int(box[2]))//2, (int(box[1])+int(box[3]))//2)

def minion_bot() -> None:
    level_up()
    results: Any = model.predict(source = "screen", stream=True, conf = 0.4, agnostic_nms = True)
    for result in results:
            if result.boxes is not None:
                print("Classes",result.boxes.cls) # 0 = cannon, 1 = champion, 2 = mage, 3 = melee, 4 = triggered_tower
                identified_objects = result.boxes.cls.tolist()
                conf_objects = result.boxes.conf.tolist()
                print("Objects",identified_objects)
                champ_center: Tuple[int, int] = (875, 500)
                try:
                    triggered_id = np.where(np.array(identified_objects) == 4)
                    triggered = np.max(np.array([conf_objects[c] for c in triggered_id]))
                    print(triggered)
                except:
                    triggered = -1
                    triggered_id = ()
                if triggered < 0.2:
                    champ_id: Tuple[Any, ...] = ()

                    Boxes = result.boxes.xyxy
                    if Boxes.tolist():
                        try:
                            champ_id = np.where(np.array(identified_objects) == 1)
                        except:
                            pass
                        no_id = champ_id + triggered_id
                        centers: List[Tuple[int, int]] = []
                        for pos, box in enumerate(Boxes):
                            if not np.isin(pos, no_id) and conf_objects[pos] > 0.4:
                                box = box.tolist()
                                centers.append(find_center(box))
                        try:
                            print("centers: ", centers)
                            if centers:
                                sorted_centers: List[Any] = priority_queue_minion(centers, champ_center)
                                attacks(sorted_centers)
                            else:
                                pyautogui.moveTo(875, 500)
                                time.sleep(0.5)
                        except Exception as e:
                            print(f"Errore durante l'attacco: {e}")
                    else:
                        pyautogui.moveTo(875, 500)
                        time.sleep(0.5)
                else:
                    Triggered()
            if keyboard.is_pressed('0'):
                sys.exit()



if __name__ == "__main__":
    minion_bot()