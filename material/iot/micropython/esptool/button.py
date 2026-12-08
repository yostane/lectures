from machine import Pin
from time import sleep

print("Hello, ESP32!")

button1 = Pin(18, Pin.IN, Pin.PULL_UP)
button2 = Pin(19, Pin.IN, Pin.PULL_UP)

while True:
    print(button1.value(), button2.value())
    sleep(0.1)