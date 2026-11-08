from gpiozero import LED
from time import sleep

led = LED(17)  # BCM GPIO17 (physical pin 11)

try:
    while True:
        led.on()
        print("LED ON")
        sleep(1)

        led.off()
        print("LED OFF")
        sleep(1)

except KeyboardInterrupt:
    pass

finally:
    led.off()
    led.close()
