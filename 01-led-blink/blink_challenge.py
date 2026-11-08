# Challenge: blink three times, then pause two seconds
from gpiozero import LED
from time import sleep

led = LED(17)

try:
    while True:
        for _ in range(3):
            led.on()
            sleep(0.2)
            led.off()
            sleep(0.2)
        sleep(2)
except KeyboardInterrupt:
    pass
finally:
    led.off()
    led.close()
