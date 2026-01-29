# Installing MicroPython on a Raspberry Pi Pico 2 W

**Design for Extended Intelligence II** — Setup guide for course activities.

This guide walks you through installing MicroPython on a Raspberry Pi Pico 2 W and setting up your development environment with VS Code or Cursor. The Pico 2 W (with WiFi and Bluetooth) is used in the course to prototype embedded intelligence and connected devices.

---

## What you need

- **Raspberry Pi Pico 2 W** (out of the box)
- **USB cable** (USB-C on the Pico 2 W side)
- **Computer** (Windows, macOS, or Linux)

---

## Step 1: Install MicroPython firmware

1. **Download** the MicroPython firmware for the Raspberry Pi Pico 2 W:  
   [mp_firmware_unofficial_latest.uf2](https://downloads.raspberrypi.com/micropython/mp_firmware_unofficial_latest.uf2)

2. **Connect the Pico 2 W to your computer:**
   - Hold down the **BOOTSEL** button (the small button on the board).
   - While holding it, plug in the USB cable.
   - Release the button after the board is connected.

   ![BOOTSEL button](images/Pico-bootsel.png)

3. **Check that the board is visible:**  
   In Finder (macOS) or File Explorer (Windows) you should see a new removable device, like when you connect a USB drive.

   ![New device in Finder](images/finder.png)

4. **Copy the firmware** into the **RPI-RP2** or **RPI-RP2350** drive:  
   Drag and drop (or copy and paste) the file **`mp_firmware_unofficial_latest.uf2`** into that drive.

5. The drive will **close automatically** when the firmware has been written. The Pico 2 W will reboot and is now running MicroPython.

---

## Step 2: Install VS Code or Cursor

Install one of the following editors:

- **VS Code** — [Download](https://code.visualstudio.com/download)
- **Cursor** — [Download](https://cursor.com/download)

---

## Step 3: Install MicroPico extensions

Install these two extensions in VS Code or Cursor:

- **MicroPico**
- **Raspberry Pi Pico**

![Extensions](images/extensions.png)

- [How to install extensions in VS Code](https://code.visualstudio.com/docs/getstarted/extensions)
- [How to install extensions in Cursor](https://cursor.com/docs/configuration/extensions)

---

## Step 4: Create a new Pico project

1. In VS Code or Cursor, open the **Command Palette**: `View > Command Palette` (or `Cmd+Shift+P` / `Ctrl+Shift+P`).

   ![Command Palette](images/palette.png)

2. Type **MicroPico** and choose **MicroPico: Create new Project**.

3. Select the folder where you want to save the project.

   ![Project folder](images/projectname.png)

4. Enter a name for the project and press **Enter**.

---

## Step 5: Test the connection

If the setup is correct you should see:

- A **file tree** on the left with a file named `blink.py`.
- At the **bottom** of the window: the Raspberry Pi Pico terminal and a **Run** button.

**Test:** Open `blink.py` and click **Run**. The onboard LED on the Pico should start blinking.

---

## Step 6: Create your main script

Create a new file (e.g. `main.py`) in the project and use it to experiment with the board and sensors.

---

## Step 7: Add the thermal printer library

1. **Add the library file** [Adafruit_Thermal.py](Adafruit_Thermal.py) to the same folder as `main.py` in your project.

2. In the file tree, **right‑click** `Adafruit_Thermal.py` and select **Upload file to Pico**.  
   This copies the library onto the Pico’s storage.

   ![Upload to Pico](images/remote.png)

3. In the **remote workspace** (Pico view) you should now see `Adafruit_Thermal.py`.

---

## Step 8: Run the thermal printer test

Use the following code to test the thermal printer (e.g. in `main.py`):

```python
from Adafruit_Thermal import *
from machine import Pin

printer = Adafruit_Thermal(bus=0, baudrate=19200, heatdots=5, heatinterval=40)

printer.println("Hello World")
```

Run the script from VS Code or Cursor; the printer should output **Hello World**.

---

## For instructors

This guide can be used as a handout or linked from the course platform. Students should complete **Steps 1–5** before activities that require a running MicroPython project. A short live demo of the BOOTSEL + firmware copy step in the first session is recommended; having one or two spare Pico 2 W boards and USB cables helps with in-class troubleshooting.
