# Build the four-servo robot dog

One servo swings each leg. A small board under the back runs them, and you drive it from your phone or a CyberBrick remote.

<img src="images/finished-dog.png" width="620" alt="The finished robot dog: an open yellow frame on four yellow legs, with a servo at each hip, a blue battery slung below, and the boards and switch on top.">

## For a remote, buy the Beginner kit and three more servos

Bambu’s CyberBrick kits hold the electronics only, and none has four of the right servo. The dog needs four of the 180° servo, [PG001](https://us.store.bambulab.com/products/9g-servo-motor-with-clutch-protection). The Beginner kit has one.

| Option | Kit price | Add | Total | What you get |
| --- | --- | --- | --- | --- |
| **Beginner Hardware Kit** ZK004 | $31.49 | 3 servos, $16.47 | $47.96 | Best fit for one dog with a remote. Both cores, both shields, battery, charger, switch, cable and one of the four servos. |
| **Separate parts, phone only** |  | Everything in the parts list | $49.51 | No remote. Costs a little more than the Beginner kit with three servos. |
| **Remote Control Kit** ZK007 | $13.99 | Core, shield and 4 servos, $36.94 | $50.93 | If you already have the core, the shield and servos, this kit alone adds the remote. |
| **Standard Car Kit and Remote Control Kit** ZK006, ZK007 | $34.98 | 3 servos, $16.47 | $51.45 | Same as the Beginner kit, with a second battery, charger and switch. |
| **Ultimate Hardware Kit** ZK003 | $55.99 | 3 servos, $16.47 | $72.46 | Boards for two builds and two remotes. Too much for one dog. |

All four kits are on [one store page](https://us.store.bambulab.com/products/cyberbrick-hardware-kit). Totals are for the electronics, at US sale prices on December 24, 2026. The Beginner kit’s usual price is $44.99. Shipping, screws and filament are extra.

### Check the servo number

- Three of the kits also hold a 360° servo, PG002. It looks alike but spins freely, so don’t use it for a leg.
- Buy three PG001, the 180° version.

### The remote needs a body

- Print Bambu’s [Official Standard Remote](https://makerworld.com/en/models/1395991).
- Choose the AAA version. It uses three alkaline AAA cells.
- The kit’s one battery and one switch then go in the dog.

### Still to buy

- The kit’s M2.5 screws don’t fit this dog. Buy the M2 screws listed below.
- A 5 V USB adapter for the charger, 1 to 2 A.

## Lay out the parts

Numbers match the exploded view. With the Beginner kit, you already have parts 6 to 9, the charger and one of the servos.

<img src="images/exploded-view.png" width="620" alt="Exploded view with numbered parts. From the top: shield, core and switch, frame, servos, horns and legs, battery and strap.">

Cables and screws are left out here.

### Print

|  | Part | How many |
| --- | --- | --- |
| <img src="images/part-1-frame.png" width="130" alt="Ladder-shaped frame"> | **1. Frame** Holds the servos, boards, switch and battery | 1 |
| <img src="images/part-2-strap.png" width="130" alt="Flat strap with two hooked arms"> | **2. Battery strap** Springy band that clicks over the frame | 1 |
| <img src="images/part-3-leg.png" width="130" alt="Straight leg with a curved foot"> | **3. Leg** All the same. The test leg is a spare | 4 |

### Buy

|  | Part | How many |
| --- | --- | --- |
| <img src="images/part-4-servo.png" width="130" alt="Small servo with two screw ears"> | **4. Clutch servo, 180°** [PG001](https://us.store.bambulab.com/products/9g-servo-motor-with-clutch-protection) | 4, $5.49 each |
| <img src="images/part-5-horn.png" width="130" alt="White single-armed horn with a round hub"> | **5. Single-armed horn** Drawn from a photo, so check the fit | 4, in the servo bags |
| <img src="images/part-6-core.png" width="130" alt="Small board with a USB-C socket"> | **6. Core** [XA003](https://us.store.bambulab.com/products/multi-function-controller-core-1pcs) | 1, $5.99 |
| <img src="images/part-7-shield.png" width="130" alt="Square board with a large socket and servo pins"> | **7. Receiver shield** [XA004](https://us.store.bambulab.com/products/remote-control-receiver-shield-1pcs), drawn with the servo plugs in | 1, $8.99 |
| <img src="images/part-8-switch.png" width="130" alt="Narrow board with a slide switch between two sockets"> | **8. Power switch** [XA007](https://us.store.bambulab.com/products/power-switch-module-with-2pin-xh2-54-connector-1pcs), with its 100 mm cable | 1, from $2.49 |
| <img src="images/part-9-battery.png" width="130" alt="Blue two-cell battery pack with a lead"> | **9. 7.4 V battery pack** [PC003](https://us.store.bambulab.com/products/14500-7-4v-800mah-li-ion-battery-1pcs) | 1, from $4.59 |
| <img src="images/part-charger.png" width="130" alt="USB charger with a two-pin plug"> | **Battery charger** [XB003](https://us.store.bambulab.com/products/7-4v-lithium-battery-charger-with-xh2-54-connector-1pcs), drawn simplified | 1, $5.49 |
| <img src="images/part-screws.png" width="130" alt="Two pan-head screws drawn enlarged, 5 and 6 mm long"> | **M2 self-tapping screws, pan head** No longer than this, or the tips stick out | 9 of 5 mm, 4 of 6 mm |

### Also buy

- 4 small cable ties, about 100 mm
- Electrical tape
- 5 V USB-A adapter, 1 to 2 A, not a fast charger

### Tools

- Small Phillips screwdriver
- Calipers or a ruler
- Small file
- USB-C data cable

### Computer and phone

- Computer with [Thonny](https://thonny.org), a free program
- Phone with Wi-Fi. You also need it to trim the legs if you use the remote

## Print the test leg before the rest

<img src="images/print-plate.png" width="620" alt="The print plate: the frame upside down, the strap on its side and four legs lying flat.">

2-robot-dog.3mf. Everything already lies the right way up for printing.

1. Measure the battery lead. It needs about 96 mm to reach the switch. If yours is shorter than 100 mm, stop here: the switch has to move.
2. Print `1-test-leg.3mf` in PLA or PETG.
3. Try a horn in its slot. It should drop in flat, with its hub standing out.
4. If it fits, print `2-robot-dog.3mf`: the frame, the strap and four legs, on one plate.
5. Leave the frame upside down, as it comes. It needs no supports that way.

Use 3 walls. The files are in the [print](print) folder.

## Charge the battery outside the dog

<img src="images/charging.png" width="620" alt="The battery, taken out of the dog, goes to its own charger.">

- Switch off, unplug the pack and take it out. Let it cool.
- Use the XB003 charger. Expect roughly two hours from empty.
- Stay with it, uncovered, on something that won’t burn. Charge between 0 and 45 °C.
- Take the pack out to store the dog. The switch alone isn’t enough.
- Stop using a pack that is swollen, dented, torn, leaking or warm. Check it after any hard drop.
- Keep the dog away from young children and pets. The battery comes out by hand, and the screws can be swallowed.

## Put it together

The part you’re adding is in color. Parts already in place are pale.

### 1. Load the programs

<img src="images/step-01-load-programs.png" width="620" alt="The core board joined to a laptop by a USB-C cable. Two files, boot.py and main.py, go onto the board.">

**You need:** Core, computer with Thonny, USB-C data cable

1. Want the remote? Pair it first: see [Use the remote](#use-the-remote).
2. Leave the core on its own. Plug it into the computer and open it in Thonny.
3. Copy every file on the core to your computer. You need them to go back to Bambu’s setup.
4. Save `boot.py` and `main.py` from the `firmware` folder onto the core. Replace the `boot.py` that is there. Change the Wi-Fi password near the top of `main.py` first, because the one in the file is public.
5. Unplug the cable.

Never use Thonny’s option to install or update MicroPython. Bambu says outside tools can ruin this board for good.

### 2. Screw on the four servos

<img src="images/step-02a-servos.png" width="620" alt="The frame upside down with four servos above it, shafts pointing outward toward the nearer end, ready to drop between the posts.">

<img src="images/step-02b-servo-screws.png" width="620" alt="Close view of one servo with its two long screws lined up with the holes in its ears.">

**You need:** Frame, 4 servos and the 8 long screws from their bags

1. Turn the frame upside down. The battery stops are nearer the nose.
2. Label the servo cables: front left, front right, rear left, rear right. Left and right are the dog’s own.
3. Pass each cable up through the frame. Set the servo between its posts, ears on the outside.
4. Point each shaft outward, toward the nearer end of the dog.
5. Drive two long screws through the ears of each servo.

All four shafts point outward. The front pair sits near the nose bar and the rear pair near the tail bar.

### 3. Plug the core into the shield

<img src="images/step-03-core-into-shield.png" width="620" alt="The shield upside down with the core above it. The USB-C socket and the battery socket are at the same edge.">

**You need:** Core, shield

1. Turn the shield over so the two long sockets face up.
2. Turn the core so its USB-C socket is at the same edge as the shield’s battery socket.
3. Check that every pin lines up, then press evenly.

The core sits flat, and the servo pins are on the other side.

### 4. Screw the shield onto the frame

<img src="images/step-04-shield-on-frame.png" width="620" alt="The shield, with the core under it, above the frame. Four screws above it line up with the corner pads.">

**You need:** 4 screws, M2 × 6 mm

1. Turn the frame the right way up.
2. Lower the shield in, core underneath. The battery socket goes on the dog’s left.
3. Drive the four screws until snug, no more. They cut into plastic.

The core’s USB-C socket shows through the opening in the left rail.

### 5. Screw on the power switch

<img src="images/step-05a-power-switch.png" width="620" alt="The switch above the rear of the frame, seen from behind. Its screw hole is next to the shield and its ends line up with notches in the rails.">

<img src="images/step-05b-tape-switch-pins.png" width="620" alt="The back of the switch board with a strip of black tape over its solder pins. The screw hole is left clear.">

**You need:** Switch, 1 screw M2 × 5 mm, electrical tape

1. Stick tape over the pins on the back of the switch. Leave the screw hole clear.
2. Bring both rear servo cables up through the frame, toward the tail.
3. Lay the switch across the rails with its screw hole next to the shield. Its ends drop into the notches.
4. Drive the screw until snug.
5. Slide the knob toward the shield. That is OFF.

The switch lies flat and can’t turn.

### 6. Plug in the servos

<img src="images/step-06a-servo-ports.png" width="620" alt="The pins on top of the shield with its battery socket nearest you. S1 and S2 are on the left, S3 and S4 on the right. From left to right each port reads S, V, G: orange, red, brown.">

<img src="images/step-06b-servo-cables.png" width="620" alt="The four servo cables run up through the frame and along the top to the pins in the middle of the shield.">

**You need:** 4 cable ties

1. Keep the battery unplugged.
2. Plug the cables in: S1 front left, S2 front right, S3 rear left, S4 rear right.
3. Match the colors: orange to S, red to V, brown to G.
4. Bundle the spare cable on top of the frame, clear of the legs and the switch.

Check every plug again. A reversed plug can ruin a servo.

### 7. Put in the battery and strap

<img src="images/step-07-battery-and-strap.png" width="620" alt="The dog upside down. The battery drops crosswise between two end stops, and the strap presses on over it until its hooks click.">

**You need:** Battery, strap

1. Leave the battery unplugged. Turn the dog over.
2. Lay the pack crosswise between the two stops, with its lead at the dog’s right.
3. Keep the side with the lead nearest the frame. The lead comes out beside the stop, not under it.
4. Press the strap on until both hooks click over the frame.

To open the strap, pull its two end tabs outward. Don’t use tools near the pack.

### 8. Connect the power

<img src="images/step-08a-power-wiring.png" width="620" alt="The dog seen from straight above, nose at the top. The battery lead runs back along the right rail to the right socket of the switch. A second cable runs from the left socket of the switch to the socket on the left edge of the shield.">

<img src="images/step-08b-switch-off-on.png" width="620" alt="The power switch. Toward the screw hole is OFF, away from it is ON.">

**You need:** The switch’s 100 mm cable

1. Check that the switch is OFF.
2. Plug the 100 mm cable into the switch’s left socket and into the shield.
3. Plug the battery lead into the switch’s right socket.
4. Follow the wires. Plus must meet plus at the switch and at the shield.
5. Tie the spare battery lead to the right rail, clear of the legs.

If plus doesn’t meet plus, don’t switch on. The plugs fit one way only, but the wiring inside the supplied cable hasn’t been checked.

### 9. Center the servos

<img src="images/step-09-phone-page.png" width="620" alt="The dog’s page on a phone: Forward, Left, Stop, Right and Back buttons, a Straighten legs button, and minus and plus buttons to trim each leg.">

**You need:** Phone

1. Keep fingers clear of the shafts and switch on. A white light on the shield shows that it has power.
2. On the phone, join the Wi-Fi network **RobotDog**. Its password is near the top of `main.py`.
3. Open **http://192.168.4.1**. If the phone warns that there’s no internet, stay connected.
4. Tap **Straighten legs**. Each shaft turns briefly, then holds still.
5. Switch off. Don’t turn the shafts by hand after this.

If nothing moves or anything gets hot, switch off, unplug the battery and check the wiring.

### 10. Screw a horn into each leg

<img src="images/step-10-horn-into-leg.png" width="620" alt="A horn on the left, a leg in the middle and two screws on the right. The arm of the horn points down at the foot and drops into the slot. The screws go in from the other side.">

**You need:** 4 legs, 4 single-armed horns, 8 screws M2 × 5 mm

1. Lay the arm of the horn in the slot, pointing at the foot. The hub stands up out of the leg.
2. Turn the leg over. Drive two screws through the slot into the horn’s holes.
3. Feel for sharp tips on the hub side and file any flush.

All four legs are the same. The horn doesn’t wobble in its slot.

### 11. Push the legs onto the servos

<img src="images/step-11-legs-on.png" width="620" alt="The two left legs lined up with their servo shafts, each with a short screw outside it. The right legs are already on.">

**You need:** 4 short screws from the servo bags

1. Leave the switch off.
2. Hold each leg with its foot straight below the shaft and push it on. The nearest notch is close enough.
3. Fix it with the short screw, through the round hole.

Each leg stays on when you pull it gently.

### 12. Trim the legs

<img src="images/step-12-trim.png" width="620" alt="Side view. The front leg hangs a few degrees off a dashed vertical line and needs trimming. The rear leg hangs straight.">

**You need:** Phone

1. Hold the dog by the nose end of its frame and switch on.
2. Open the page and tap **Straighten legs**.
3. Tap − or + for each leg until it hangs straight down. Plus moves the foot forward.

All four legs hang straight. The core remembers the settings.

### 13. Test it, then set it down

<img src="images/step-13-test.png" width="620" alt="Side view of the legs swinging. The foot steps quickly through the air toward the nose, then pushes slowly back.">

**You need:** A flat floor

1. Hold the dog in the air, clear of the legs, and tap **Forward**.
2. Check that no leg rubs or catches a wire, and that the quick part of each swing goes toward the nose. Tap **Stop**.
3. If one leg swings the wrong way, check which port it is in.
4. Set the dog on the floor and drive it. It keeps going until you tap **Stop**.

Use the floor, not a table: it can walk off the edge. If the phone loses contact, the dog should stand still within about two seconds.

## Use the remote

The remote has its own program for the dog, in `firmware/remote`. It learns your two sticks the first time it runs, so it doesn’t matter which ports they use. It has only been tested in simulation, not with a real remote.

<img src="images/remote-sticks.png" width="620" alt="A two-stick remote. First hold the walk stick forward, then hold the turn stick to the left.">

<img src="images/remote-lights.png" width="620" alt="Light colors: amber waiting for the remote, purple learn the walk stick, light blue learn the turn stick, green ready, red stopped.">

1. **Pair first, before step 1.** Build Bambu’s remote. Plug the dog’s core into the shield, as in step 3. Leave Bambu’s own files on both cores.
2. Connect the dog’s core by USB, with no battery. In Bambu’s CyberBrick desktop app, add both boards, drag them to the controller and receiver boxes, then choose **Pair device**. The core’s light should turn steady yellow.
3. **Build the dog with the phone program.** Take the core out again and follow steps 1 to 13. The remote uses the trims you save there.
4. **Change programs.** Switch off and unplug the battery. Connect USB and save `boot.py` and `main.py` from `firmware/remote` over the old ones. Keep `trim.json`. Unplug the USB cable.
5. **Teach it the sticks.** Turn on the dog, then the remote. Watch the light on the core, under the shield. At purple, hold the walk stick forward for a second, then let go. At light blue, do the same with the turn stick to the left. The legs stay still.
6. **Test it in the air.** At green, push forward, then turn the remote off. The legs should stand still within about a second. If they don’t, switch the dog off and go back to the phone program.

To teach it again, delete `remote.json` from the core. To go back to the phone, save the two files from `firmware` again. If the light stays amber, the remote isn’t being heard: check its cells, then pair again with Bambu’s files on the core.

## If something isn’t right

**No white light on the shield**

Check that the switch is ON, both plugs are pressed home and the pack is charged.

**The phone can’t find RobotDog**

Look at the core’s light. Blue means the program is running. Red means it has stopped: switch off and on again.

**One leg moves the wrong way**

It is in the wrong port. Front left is S1, front right S2, rear left S3 and rear right S4.

**A leg sits a few degrees off**

Trim it. If trim isn’t enough, switch off, take the leg off and move it one notch.

**A leg clicks and slips**

That is the servo’s clutch protecting it. Tap Stop, switch off and look for what is blocking the leg.

**It walks in a curve**

Trim the legs again, then check for a loose horn screw.

**It slows down or restarts**

Switch off and charge the pack.

**You want to change the program**

Switch off and unplug the battery. Then plug USB-C into the core at the dog’s left, below the shield. Unplug USB before the battery goes back in.

Nothing here has been printed or run on real hardware yet. In simulation the dog walks about 45 mm a second. Have someone qualified check the design before you rely on it.
