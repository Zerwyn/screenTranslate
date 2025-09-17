import time
import easyocr
import numpy as np

from PIL import ImageGrab
from pynput import mouse
from googletrans import Translator


points = []

# capture coordinate of mouse on click
def on_click(x, y, _, pressed):
    if pressed:
        points.append((x, y))
        print(f"Clic {len(points)} -> ({x},{y})")
        if len(points) == 2:  # après 2 clics, on a notre rectangle
            return False  # stop listener

print("Clique deux fois pour définir le rectangle de capture...")
with mouse.Listener(on_click=on_click) as listener:
    listener.join()

# Build rectangle from the 2 points
(x1, y1), (x2, y2) = points
rect = (min(x1, x2), min(y1, y2), max(x1, x2), max(y1, y2))

print("Rectangle de capture :", rect)


translator = Translator()
reader = easyocr.Reader(['ja'], gpu=False)

def capture():
    img = ImageGrab.grab(bbox=rect)
    img_np = np.array(img)
    res = ''.join(reader.readtext(img_np, detail = 0))
    return res

def translate(text):
    # print(text)
    translation = translator.translate(text, src='ja', dest='fr').text
    print('-------------------')
    print(translation)
    print('-------------------')

# while True:
    # time.sleep(5) # replace with something better, like a shortcut to capture+translate
translate(capture())

# Test sample

#  精進湖民宿村「樹海荘」は、青木ケ原樹海の中にあり、雄大な富士、
#  鮮やかな四季に染まる精進湖を目の前に緑の大自然に囲まれたすばらしい場所に位置します.

#  富士山を眺めながら湖での釣り、ボート遊び、東海自然歩道で自然の散策、
#  サイクリングなど四季を通じて大自然に親しめます。真夏でも２５℃を越えることなく快適な時を過ごしていただけることでしょう.

#  また、湖のコイ、姫マス、ワカサギ、山菜、なめこなど新鮮な味覚を心ゆくまでお楽しみいただけます