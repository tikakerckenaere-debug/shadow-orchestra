# Shadow Orchestra — Build Journal

This is my build journal for Shadow Orchestra. I originally wrote it on [Fallen](https://fallen.hackclub.com/projects/prj_PjBF2X) (Hack Club), with photos and screenshots for every entry. Each entry below links to the original Fallen journal, where you can see the pictures.

**Total journaled time: 25.16 h** over 26 entries (31 Oct – 2 Dec 2026).
Most sessions were tracked with Lapse / Hackatime. A few were journaled without a tracker running (I forgot to restart Lapse or the tab closed); those are noted below.

---

| # | Date | Time | What I did | Link |
|---|---|---|---|---|
| 1 | 31 Oct 2026 | 0.67 h | Learned about current, voltage and resistance for connecting the sensors; took notes. | [journal](https://fallen.hackclub.com/projects/prj_PjBF2X#journal-jrn_rPeHlk) |
| 2 | 31 Oct 2026 | 0.42 h | Learned Ohm's law so I can connect sensors and lights safely. | [journal](https://fallen.hackclub.com/projects/prj_PjBF2X#journal-jrn_1WzHqB) |
| 3 | 31 Oct 2026 | 0.68 h | Learned the basic components: resistors, capacitors, diodes, transformers, inductors, transistors, thyristors. | [journal](https://fallen.hackclub.com/projects/prj_PjBF2X#journal-jrn_K8LHQx) |
| 4 | 31 Oct 2026 | 0.90 h | First breadboard circuits with LEDs, Ohm's law exercises. | [journal](https://fallen.hackclub.com/projects/prj_PjBF2X#journal-jrn_romHvG) |
| 5 | 1 Nov 2026 | 1.03 h | Researched sensors: ultrasonic (interference between sensors), PIR (impractical), ToF single-zone vs multizone. Chose a **multizone ToF sensor**. Tried buzzers. | [journal](https://fallen.hackclub.com/projects/prj_PjBF2X#journal-jrn_K3OHw8) |
| 6 | 1 Nov 2026 | 1.37 h | Picked the VL53L5CX 8×8 ToF sensor family, experimented with parts I had, researched PCBs, learned that voltage changes a buzzer's frequency. | [journal](https://fallen.hackclub.com/projects/prj_PjBF2X#journal-jrn_rvxH2k) |
| 7 | 1 Nov 2026 | 0.37 h | Connected an Arduino board to my laptop, first (failed) attempt at buzzer code. | [journal](https://fallen.hackclub.com/projects/prj_PjBF2X#journal-jrn_1YRH84) |
| 8 | 2 Nov 2026 | 0.63 h | Learned about microcontroller pins: I2C, ADC/DAC, GPIO, UART, PWM, touch pins, MOSFETs, voltage regulators. | [journal](https://fallen.hackclub.com/projects/prj_PjBF2X#journal-jrn_LxHmZo) |
| 9 | 2 Nov 2026 | 1.35 h | First schematic sketch with a microcontroller module, USB converter, boot and reset pins (forgot GND at first). | [journal](https://fallen.hackclub.com/projects/prj_PjBF2X#journal-jrn_mEHxXm) |
| 10 | 3 Nov 2026 | 1.00 h | Connected USB to the microcontroller in the schematic; got stuck testing sensors. | [journal](https://fallen.hackclub.com/projects/prj_PjBF2X#journal-jrn_JjHVEG) |
| 11 | 4 Nov 2026 | 1.00 h | Found the documentation for the custom Fri3d ToF sensor board (VCC, GND, SDA, SCL). Switched to the **RP2040-Zero**. Wired sensor to board with jumper wires. Paused the custom PCB idea. | [journal](https://fallen.hackclub.com/projects/prj_PjBF2X#journal-jrn_DdHQMZ) |
| 12 | 4 Nov 2026 | 0.53 h | Installed the RP2040 board package in Arduino IDE, fixed bootloader upload problem, got a blinking LED. | [journal](https://fallen.hackclub.com/projects/prj_PjBF2X#journal-jrn_qyHgZW) |
| 13 | 5 Nov 2026 | 1.00 h | Installed sensor libraries, uploaded first code (fixed wrong COM port), no sensor data yet. | [journal](https://fallen.hackclub.com/projects/prj_PjBF2X#journal-jrn_GyHbwE) |
| 14 | 5 Nov 2026 | 1.00 h | Wrote my own I2C scanner — "No I2C devices found". *Partly untracked (Lapse stopped).* | [journal](https://fallen.hackclub.com/projects/prj_PjBF2X#journal-jrn_vxHVpD) |
| 15 | 5 Nov 2026 | 1.00 h | **Found the bug:** GND and 3.3 V were on the wrong pins. After fixing the wiring, the I2C scanner found the sensor. | [journal](https://fallen.hackclub.com/projects/prj_PjBF2X#journal-jrn_omHp3v) |
| 16 | 6 Nov 2026 | 2.50 h | Got I2C communication working, wrote an annotated I2C scanner, first 8×8 data readings. *Timelapse shows 1.83 h (paused and forgot to restart).* | [journal](https://fallen.hackclub.com/projects/prj_PjBF2X#journal-jrn_VWHJdB) |
| 17 | 6 Nov 2026 | 1.00 h | Final sensor test using the library's error codes; learned C++ debugging. *Lapse recording was lost (tab closed by accident).* | [journal](https://fallen.hackclub.com/projects/prj_PjBF2X#journal-jrn_xMHd89) |
| 18 | 7 Nov 2026 | 2.02 h | Wrote my own Arduino code to print the 8×8 grid in the serial monitor (tabs between values, missing data shown as -1) so Python can read it. | [journal](https://fallen.hackclub.com/projects/prj_PjBF2X#journal-jrn_zeHP5G) |
| 19 | 7 Nov 2026 | 0.50 h | Decided not to make a custom PCB (already have the parts). Created the GitHub repo, README and uploaded code. | [journal](https://fallen.hackclub.com/projects/prj_PjBF2X#journal-jrn_DdHQ4m) |
| 20 | 7 Nov 2026 | 0.73 h | Python program that reads the sensor data over serial and shows a coloured 8×8 visual. | [journal](https://fallen.hackclub.com/projects/prj_PjBF2X#journal-jrn_aGHBJ8) |
| 21 | 8 Nov 2026 | 1.00 h | Tried LEDs and buzzers, switched to laptop sound with Python. Designed the instrument: each zone = a piano note, closer = louder, low C on the left, high C on the right. | [journal](https://fallen.hackclub.com/projects/prj_PjBF2X#journal-jrn_vxHVA6) |
| 22 | 8 Nov 2026 | 1.00 h | Debugged "COM port busy": the serial connection was opened inside the loop. Fixed it. | [journal](https://fallen.hackclub.com/projects/prj_PjBF2X#journal-jrn_aGHwxo) |
| 23 | 9 Nov 2026 | 2.08 h | Improved the interface with Matplotlib colormaps; started with pypiano for sound. | [journal](https://fallen.hackclub.com/projects/prj_PjBF2X#journal-jrn_EmHbOk) |
| 24 | 10 Nov 2026 | 0.55 h | Got the synthesizer working on Windows and **connected the sensor to piano sounds**. | [journal](https://fallen.hackclub.com/projects/prj_PjBF2X#journal-jrn_AVHqAR) |
| 25 | 12 Nov 2026 | 0.55 h | Imports broke after an update; reinstalled most Python packages. | [journal](https://fallen.hackclub.com/projects/prj_PjBF2X#journal-jrn_6YHgDq) |
| 26 | 2 Dec 2026 | 0.28 h | Made the wiring diagram in KiCad with the RP2040-Zero symbol and added it to GitHub. | [journal](https://fallen.hackclub.com/projects/prj_PjBF2X#journal-jrn_QvHdnP) |

**Total: 25.16 h**
