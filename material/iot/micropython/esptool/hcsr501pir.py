from machine import Pin
import time

PirSensor = Pin(18, Pin.IN, Pin.PULL_DOWN)

def motion_det():
  if PirSensor.value() == 1:
    print("motion detected")
  else:
    print("no motion")
  time.sleep(0.1)

while True:
  motion_det()