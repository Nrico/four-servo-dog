# Four-servo robot dog, driven from a phone.
# CyberBrick Multi-Function Core (XA003) on the Remote Control Receiver Shield (XA004).
# MicroPython. Uses only what is already on the board. Save it on the board as main.py.
#
# Servo ports: 1 front left, 2 front right, 3 rear left, 4 rear right
# (left and right are the dog's own).
#
# On your phone, join the Wi-Fi network below, then open http://192.168.4.1

import asyncio
import json
import time

import network
from machine import PWM, Pin
from neopixel import NeoPixel

# ---- Settings to change --------------------------------------------------

WIFI_NAME = "RobotDog"
WIFI_PASSWORD = "walkies-2026"   # at least 8 characters. This one is public, so change it.

STEP_RATE = 1.2   # steps a second. Capped at MAX_STEP_RATE.
SWING = 18        # degrees each way. Capped at MAX_SWING.

# ---- Nothing below needs changing ----------------------------------------

MAX_STEP_RATE = 1.4
MAX_SWING = 18
MAX_TRIM = 15
RAMP_UP = 2.0        # seconds to build up to a full stride
RAMP_DOWN = 0.5      # seconds to come to a stop
TURN = 0.3           # stride of the inside legs in a turn
LOST_MS = 1500       # stop if the phone goes quiet for this long
RELAX_MS = 60000     # let the legs go loose after standing this long

LEGS = ("FL", "FR", "RL", "RR")
SERVO_PIN = {"FL": 3, "FR": 2, "RL": 1, "RR": 0}   # shield servo ports 1, 2, 3, 4
CENTER = {"FL": 6, "FR": 6, "RL": -6, "RR": -6}
FORWARD = {"RL": 0.0, "FL": 0.25, "RR": 0.5, "FR": 0.75}
REVERSE = {"FL": 0.0, "RL": 0.25, "FR": 0.5, "RR": 0.75}
COMMANDS = ("stop", "forward", "back", "left", "right", "straight")
TRIM_FILE = "trim.json"


def limit(value, low, high):
    return max(low, min(high, value))


def toward(value, target, step):
    return min(target, value + step) if value < target else max(target, value - step)


class Dog:
    def __init__(self):
        self.pwm = {}
        for leg in LEGS:
            self.pwm[leg] = PWM(Pin(SERVO_PIN[leg]), freq=50, duty_u16=0)
        self.trim = load_trim()
        self.command = "stop"
        self.heard = time.ticks_ms()
        self.awake = False
        self.idle_since = time.ticks_ms()
        self.t = 0.0
        self.direction = 1       # 1 forward, -1 back
        self.stride = 0.0        # 0 standing, 1 full stride
        self.side = {"L": 1.0, "R": 1.0}
        self.rate = limit(STEP_RATE, 0.2, MAX_STEP_RATE)
        self.swing = limit(SWING, 0, MAX_SWING)

    def order(self, command):
        self.command = command
        self.heard = time.ticks_ms()

    def foot(self, leg):
        """Leg angle in degrees. 0 is straight down, plus is foot forward."""
        offsets = FORWARD if self.direction > 0 else REVERSE
        p = (self.rate * self.t - offsets[leg]) % 1.0
        if p < 0.25:                       # quick step through the air
            s = -1 + 2 * p / 0.25
        else:                              # slow push along the floor
            s = 1 - 2 * (p - 0.25) / 0.75
        size = self.swing * self.stride * self.side[leg[1]]
        return CENTER[leg] + self.direction * size * s

    def write(self, leg, foot):
        # The two sides are mirrored. 0 to 180 degrees is 500 to 2500 microseconds.
        foot += self.trim[leg]
        angle = 90 + foot if leg[1] == "R" else 90 - foot
        angle = limit(angle, 45, 135)
        self.pwm[leg].duty_ns(int((500 + angle * 2000 / 180) * 1000))

    def off(self):
        for leg in LEGS:
            self.pwm[leg].duty_u16(0)
        self.awake = False

    def step(self, dt):
        """Move everything on by dt seconds."""
        want = self.command
        if want in ("forward", "back", "left", "right"):
            direction = -1 if want == "back" else 1
            if direction != self.direction and self.stride > 0:
                # Come to a stand before changing direction
                self.stride = toward(self.stride, 0.0, dt / RAMP_DOWN)
            else:
                if self.stride == 0:
                    self.direction = direction
                    self.t = 0.0
                self.stride = toward(self.stride, 1.0, dt / RAMP_UP)
        else:
            self.stride = toward(self.stride, 0.0, dt / RAMP_DOWN)
        left = TURN if want == "left" else 1.0
        right = TURN if want == "right" else 1.0
        self.side["L"] = toward(self.side["L"], left, dt / RAMP_DOWN)
        self.side["R"] = toward(self.side["R"], right, dt / RAMP_DOWN)
        self.t += dt
        for leg in LEGS:
            if want == "straight" and self.stride == 0:
                self.write(leg, 0)
            else:
                self.write(leg, self.foot(leg))

    async def run(self):
        last = time.ticks_ms()
        while True:
            now = time.ticks_ms()
            # A hiccup makes the dog pause, never lurch
            dt = min(time.ticks_diff(now, last) / 1000, 0.05)
            last = now
            if time.ticks_diff(now, self.heard) > LOST_MS and self.command != "stop":
                self.command = "stop"
            if self.command != "stop" or self.stride > 0:
                self.idle_since = now
                if not self.awake:
                    # One leg at a time, so all four don't start together
                    for leg in LEGS:
                        self.write(leg, 0 if self.command == "straight" else CENTER[leg])
                        await asyncio.sleep_ms(200)
                    self.awake = True
                    last = time.ticks_ms()
            if self.awake:
                self.step(dt)
                if time.ticks_diff(now, self.idle_since) > RELAX_MS:
                    self.off()
            await asyncio.sleep_ms(15)


def load_trim():
    trim = {leg: 0 for leg in LEGS}
    try:
        with open(TRIM_FILE) as f:
            saved = json.load(f)
        for leg in LEGS:
            trim[leg] = limit(int(saved.get(leg, 0)), -MAX_TRIM, MAX_TRIM)
    except (OSError, ValueError, TypeError, AttributeError):
        pass
    return trim


def save_trim(trim):
    with open(TRIM_FILE, "w") as f:
        json.dump(trim, f)


PAGE = """<!DOCTYPE html><html><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,user-scalable=no">
<title>Robot dog</title><style>
body{font:18px system-ui;background:#15181c;color:#eee;margin:0;padding:16px;text-align:center;
-webkit-user-select:none;user-select:none;touch-action:manipulation}
.pad{display:grid;grid-template-columns:repeat(3,1fr);gap:10px;max-width:380px;margin:12px auto}
button{font:inherit;color:#fff;background:#39424d;border:0;border-radius:14px;padding:22px 4px}
button.on{background:#2b8a4b}#stop{background:#b3372f}
.t{display:grid;grid-template-columns:1fr 60px 50px 60px;gap:8px;align-items:center;max-width:380px;
margin:8px auto;text-align:left}.t button{padding:12px 0}.t b{text-align:center}
p{color:#aab;font-size:15px}</style></head><body>
<div id="msg">Connecting...</div>
<div class="pad"><i></i><button data-c="forward">Forward</button><i></i>
<button data-c="left">Left</button><button id="stop" data-c="stop">Stop</button>
<button data-c="right">Right</button>
<i></i><button data-c="back">Back</button><i></i></div>
<button data-c="straight" style="padding:14px 22px">Straighten legs</button>
<p>Hold the dog off the floor, press Straighten legs, then use - and + until each leg hangs
straight down. Plus moves the foot forward. It remembers.</p>
<div id="trim"></div><script>
var cmd='stop',busy=false,N={FL:'Front left',FR:'Front right',RL:'Rear left',RR:'Rear right'};
var msg=document.getElementById('msg'),box=document.getElementById('trim');
function get(u){var c=new AbortController(),k=setTimeout(function(){c.abort()},1200);
return fetch(u,{cache:'no-store',signal:c.signal}).then(function(r){return r.json()})
.finally(function(){clearTimeout(k)})}
function show(s){msg.textContent='Connected';for(var l in N)document.getElementById(l).textContent=s.trim[l]}
function paint(){document.querySelectorAll('[data-c]').forEach(function(b){
b.className=b.dataset.c==cmd&&cmd!='stop'?'on':''})}
function send(){if(busy)return;busy=true;var c=cmd;get('/go?c='+c).then(show)
.catch(function(){msg.textContent='No answer from the dog'}).finally(function(){busy=false;if(c!=cmd)send()})}
for(var l in N){var d=document.createElement('div');d.className='t';
d.innerHTML='<span>'+N[l]+'</span><button data-l="'+l+'" data-d="-1">-</button><b id="'+l+
'">0</b><button data-l="'+l+'" data-d="1">+</button>';box.appendChild(d)}
document.querySelectorAll('[data-c]').forEach(function(b){b.onclick=function(){cmd=b.dataset.c;paint();send()}});
document.querySelectorAll('[data-l]').forEach(function(b){b.onclick=function(){
get('/trim?l='+b.dataset.l+'&d='+b.dataset.d).then(show).catch(function(){})}});
document.addEventListener('visibilitychange',function(){if(document.hidden){cmd='stop';paint();send()}});
setInterval(send,400);send();
</script></body></html>"""


def parse(line):
    """'GET /go?c=stop HTTP/1.1' -> ('/go', {'c': 'stop'})"""
    parts = line.decode().split(" ")
    if len(parts) < 2 or parts[0] != "GET":
        return None, {}
    path, _, query = parts[1].partition("?")
    values = {}
    for pair in query.split("&"):
        key, _, value = pair.partition("=")
        values[key] = value
    return path, values


def make_handler(dog):
    async def answer(writer, status, kind, body):
        body = body.encode()
        head = "HTTP/1.0 {}\r\nContent-Type: {}\r\nContent-Length: {}\r\nConnection: close\r\n\r\n"
        writer.write(head.format(status, kind, len(body)).encode())
        for i in range(0, len(body), 512):
            writer.write(body[i:i + 512])
            await writer.drain()

    async def serve(reader, writer):
        line = await reader.readline()
        for _ in range(40):
            header = await reader.readline()
            if not header or header == b"\r\n":
                break
        path, values = parse(line)
        if path == "/":
            await answer(writer, "200 OK", "text/html", PAGE)
            return
        if path == "/go" and values.get("c") in COMMANDS:
            dog.order(values["c"])
        elif path == "/trim" and values.get("l") in LEGS and values.get("d") in ("1", "-1"):
            leg = values["l"]
            dog.trim[leg] = limit(dog.trim[leg] + int(values["d"]), -MAX_TRIM, MAX_TRIM)
            save_trim(dog.trim)
        else:
            await answer(writer, "404 Not Found", "text/plain", "Not found")
            return
        await answer(writer, "200 OK", "application/json",
                     json.dumps({"c": dog.command, "trim": dog.trim}))

    async def handler(reader, writer):
        try:
            await asyncio.wait_for(serve(reader, writer), 3)
        except (OSError, ValueError, asyncio.TimeoutError):
            pass
        finally:
            try:
                writer.close()
                await writer.wait_closed()
            except OSError:
                pass

    return handler


def start_wifi():
    ap = network.WLAN(network.AP_IF)
    ap.active(True)
    # 3 is WPA2. "authmode" is the name the board's own documents use for it.
    try:
        ap.config(ssid=WIFI_NAME, key=WIFI_PASSWORD, authmode=3)
    except (ValueError, TypeError):
        ap.config(ssid=WIFI_NAME, key=WIFI_PASSWORD, security=3)
    return ap


async def main():
    light = NeoPixel(Pin(8, Pin.OUT), 1)
    dog = Dog()
    try:
        light[0] = (0, 0, 20)              # blue: ready for your phone
        light.write()
        ap = start_wifi()
        print("Join", WIFI_NAME, "then open http://" + ap.ifconfig()[0])
        await asyncio.start_server(make_handler(dog), "0.0.0.0", 80)
        await dog.run()
    finally:
        dog.off()
        light[0] = (20, 0, 0)              # red: the program has stopped
        light.write()


if __name__ == "__main__":
    asyncio.run(main())
