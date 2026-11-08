from gpiozero import LED, Button
from signal import pause

# LED on GPIO17 (pin 11), button on GPIO27 (pin 13) with debouncing
led = LED(17)
button = Button(27, pull_up=True, bounce_time=0.05)

# Make sure the LED starts off
led.off()

# The LED follows the button: on while pressed, off when released
button.when_pressed = led.on
button.when_released = led.off

print("Press the button to turn the LED on.")
print("Press Ctrl+C to exit.")

try:
    pause()
except KeyboardInterrupt:
    print("\nExiting program...")
finally:
    led.off()
    led.close()
    button.close()
