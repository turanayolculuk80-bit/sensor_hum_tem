from machine import Pin, PWM, SPI, RTC
import os
import sdcard
import dht
import time
import json


sensor = dht.DHT11(Pin(26))
buzzer = PWM(Pin(27), freq = 500)
rtc =RTC()

s =  input("Pls Enter date and time ,(YYYY-MM-DD HH:MM:SS):")
date, clock = s.split()
y, mo , d = map(int, date.split("-"))
hh, mm ,ss = map(int, clock.split(":"))
rtc.datetime((y, mo, d, 0, hh, mm, ss, 0))



spi = SPI(
    0,
    baudrate=1_000_000,
    polarity=0,
    phase=0,
    sck=Pin(18),
    mosi=Pin(19),
    miso=Pin(20)
    )

cs = Pin(23, Pin.OUT)
sd = sdcard.SDCard(spi,cs)
os.mount(os.VfsFat(sd), "/sd")


def iso_time():
    t = time.localtime()
    return f"{t[0]:04d}-{t[1]:02d}-{t[2]:02d} {t[3]:02d}:{t[4]:02d}:{t[5]:02d}"


while True:
    try:
        sensor.measure()  

        hum = sensor.humidity()
        tem = sensor.temperature()
        record= {"ts": iso_time(), "humidity": hum, "temperature": tem}
        
        with open("/sd/test.log", "a") as f:
            f.write(json.dumps(record) + "\n")
            
        print("LOG:", record)
        time.sleep(600)
        
    except Exception as e:
         print("Fail:", e)
         time.sleep(2)
        
        
        
  

