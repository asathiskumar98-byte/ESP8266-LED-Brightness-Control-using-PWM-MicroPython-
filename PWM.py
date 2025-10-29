#GPIO2 = LED1
#GPIO16 = LED2

import machine
import utime

led = machine.Pin(2,machine.Pin.OUT)

pwm = machine.PWM(led)

pwm.init(freq=1000, duty=900)

def pwm_duty(duty):
    pwm.duty(duty)

while True:
    for x in range(1020, 0, -5):
        pwm.duty(x)
        utime.sleep_ms(10)
    utime.sleep_ms(500)
    for x in range(0, 1020, 5):
        pwm.duty(x)
        utime.sleep_ms(10)
    utime.sleep_ms(500)