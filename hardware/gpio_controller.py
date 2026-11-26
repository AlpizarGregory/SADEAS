import threading

from gpiozero import LED, Button
from time import sleep

from constants import PIN_GREEN_LED, PIN_RED_LED, PIN_BUTTON


stop_event = threading.Event()

# Hardware definition
green_led = LED(PIN_GREEN_LED)
red_led = LED(PIN_RED_LED)
button = Button(PIN_BUTTON, pull_up=True, bounce_time=0.05, hold_time=3)


def notify_success():
    green_led.on()
    red_led.off()


def notify_failure_or_waiting():
    red_led.on()
    green_led.off()


def notify_start_recording():
    for _ in range(3):
        green_led.on()
        sleep(0.5)
        green_led.off()
        sleep(0.5)

def notify_shutting_down():
    for _ in range(3):
        red_led.on()
        sleep(0.5)
        red_led.off()
        sleep(0.5)

def shutdown_requested():
    stop_event.set()

button.when_held = shutdown_requested

