# Four-servo robot dog, driven from a CyberBrick remote.
# CyberBrick Multi-Function Core (XA003) on the Remote Control Receiver Shield (XA004).
# MicroPython. Uses only what is already on the board. Save it on the board as main.py.
#
# Before you load this:
#   1. Pair the remote and this core in Bambu's CyberBrick app, with Bambu's own files on the core.
#   2. Trim the legs with the phone program. This program reads the same trim.json.
#
# The first time it runs, it learns your remote. The legs stay still.
#   Purple light: push the stick for walking FORWARD and hold it for a second, then let go.
#   Light blue light: push the stick for turning to the LEFT and hold it, then let go.
#   Green light: ready.
# To teach it again, delete remote.json from the board.

import asyncio
import json
import time

import rc_module
from machine import PWM, Pin
from neopixel import NeoPixel

# ---- Settings to change --------------------------------------------------

STEP_RATE = 1.2   # steps a second. Capped at MAX_STEP_RATE.
SWING = 18        # degrees each way. Capped at MAX_SWING.

# ---- Nothing below needs changing ----------------------------------------

MAX_STEP_RATE = 1.4
MAX_SWING = 18
MAX_TRIM = 15
RAMP_UP = 2.0        # seconds to build up to a full stride
RAMP_DOWN = 0.5      # seconds to come to a stop
TURN = 0.3           # stride of the inside legs in a turn
LOST_MS = 1500       # stop if the remote goes quiet for this long
RELAX_MS = 60000     # let the legs go loose after standing this long

LEGS = ("FL", "FR", "RL", "RR")
SERVO_PIN = {"FL": 3, "FR": 2, "RL": 1, "RR": 0}   # shield servo ports 1, 2, 3, 4
CENTER = {"FL": 6, "FR": 6, "RL": -6, "RR": -6}
FORWARD = {"RL": 0.0, "FL": 0.25, "RR": 0.5, "FR": 0.75}
REVERSE = {"FL": 0.0, "RL": 0.25, "FR": 0.5, "RR": 0.75}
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


# ---- The remote ----------------------------------------------------------

REMOTE_FILE = "remote.json"
NAMES = ("L1", "L2", "L3", "R1", "R2", "R3")   # the remote's six stick inputs, 0 to 4095
PUSHED = 900         # this far from rest counts as pushed
TEACH = 1200         # this far, while learning
HOLD_MS = 700        # and held for this long
RED, AMBER, GREEN = (20, 0, 0), (16, 8, 0), (0, 16, 0)
PURPLE, LIGHT_BLUE = (14, 0, 18), (0, 12, 16)


def sticks():
    """The six stick readings, or None if the remote can't be heard."""
    data = rc_module.rc_slave_data()
    if not data or len(data) < 6 or not any(data):
        return None
    return list(data[:6])


async def rest_readings():
    """Wait for the remote, then for a second in which nobody touches a stick."""
    first, since = None, 0
    while True:
        now = time.ticks_ms()
        r = sticks()
        if r is None:
            first = None
        elif first is None or max(abs(a - b) for a, b in zip(r, first)) > 150:
            first, since = r, now
        elif time.ticks_diff(now, since) > 1000:
            return first
        await asyncio.sleep_ms(20)


async def learn(rest, skip=None):
    """Return (input, way) for the stick that is pushed and held."""
    found, since = None, 0
    while True:
        now = time.ticks_ms()
        r = sticks()
        best = None
        if r:
            far = [0 if i == skip else r[i] - rest[i] for i in range(6)]
            i = max(range(6), key=lambda n: abs(far[n]))
            if abs(far[i]) > TEACH:
                best = (i, 1 if far[i] > 0 else -1)
        if best != found:
            found, since = best, now
        elif best and time.ticks_diff(now, since) > HOLD_MS:
            return best
        await asyncio.sleep_ms(20)


def load_remote():
    try:
        with open(REMOTE_FILE) as f:
            d = json.load(f)
        walk, turn = d["walk"], d["turn"]
        if (walk[0] in range(6) and turn[0] in range(6) and walk[0] != turn[0]
                and walk[1] in (1, -1) and turn[1] in (1, -1)):
            return walk, turn
    except (OSError, ValueError, TypeError, KeyError, IndexError):
        pass
    return None


def choose(r, rest, walk, turn):
    """Which command the sticks ask for."""
    w = (r[walk[0]] - rest[walk[0]]) * walk[1]
    t = (r[turn[0]] - rest[turn[0]]) * turn[1]
    if max(abs(w), abs(t)) < PUSHED:
        return "stop"
    if abs(t) > abs(w):
        return "left" if t > 0 else "right"
    return "forward" if w > 0 else "back"


async def follow(dog, show):
    show(AMBER)
    rest = await rest_readings()
    known = load_remote()
    if known is None:
        show(PURPLE)
        walk = await learn(rest)
        show(AMBER)
        await rest_readings()
        show(LIGHT_BLUE)
        turn = await learn(rest, skip=walk[0])
        show(AMBER)
        await rest_readings()
        with open(REMOTE_FILE, "w") as f:
            json.dump({"walk": walk, "turn": turn}, f)
        known = walk, turn
    walk, turn = known
    print("Walk:", NAMES[walk[0]], " Turn:", NAMES[turn[0]])
    show(GREEN)
    while True:
        r = sticks()
        if r is None:
            # Remote off or out of range: stop, and don't start again
            # until it is back with its sticks let go
            dog.order("stop")
            show(AMBER)
            rest = await rest_readings()
            show(GREEN)
        else:
            dog.order(choose(r, rest, walk, turn))
        await asyncio.sleep_ms(20)


async def main():
    light = NeoPixel(Pin(8, Pin.OUT), 1)

    def show(color):
        light[0] = color
        light.write()

    dog = Dog()
    try:
        if rc_module.rc_slave_init() is False:
            raise RuntimeError("The remote-control radio did not start")
        await asyncio.gather(dog.run(), follow(dog, show))
    finally:
        dog.off()
        show(RED)                          # red: the program has stopped


if __name__ == "__main__":
    asyncio.run(main())
