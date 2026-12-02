

<h1 align="center"> Shadow Orchestra!!!</h1>
<p align="center">
  <b>HEYYYY</b>
</p>

<p align="center">
  <i>An invisible instrument controlled by movement.</i>
</p>

<p align="center">
  A combination of music, electronics,  sensors and a little bit of magic
</p>

##  What's Shadow Orchestra?

I like music. I'm interested in sensors, electronics and programming, and I loooove learning new things.

So I combine all three!

Shadow Orchestra is an interactive musical instrument that turns hand movements into piano sounds. "so cooool!"

Instead of pressing physical keys, you interact with an 8×8 Time-of-Flight ToF sensor grid. The sensor detects distances across different zones, and these measurements are used to trigger musical notes.

<b>Are you ready to see some music magic?<b>

##  How it works?

<p align="center">
  <b>code<b>
 ↓
     <br>
  <b>USB Serial</b>
     ↓
     <br>
  <b>RP2040-Zero</b>
  ↓
    <br>
  <b>Hand movements</b>
  ↓
  <br>
  <b>8×8 ToF sensor</b>
  ↓
  <br>
  <b>RP2040-Zero</b>
  ↓
  <br>
  <b>USB Serial</b>
  ↓
  <br>
  <b>Python processing</b>
  ↓
  <br>
  <b> Piano sounds</b>
</p>

1. The ToF sensor detects objects and movements.
2. The RP2040-Zero reads the sensor measurements.
3. Data is transmitted to a computer over USB serial.
4. A Python program processes the incoming data.
5. Different zones of the sensor grid trigger different piano notes. eeeeeeeh yay

##  Hardware

| Component | Purpose |
|---|---|
| RP2040-Zero | Microcontroller |
| Custom Fri3d ToF sensor | 8×8 distance measurements |
(You can use any develpment board with a tof sensor but this is the one i had lying around)
<img width="1200" height="1600" alt="1000058149" src="https://github.com/user-attachments/assets/7d4d3b5a-81f7-4170-8ab9-a13122e2308b" />
<img width="1200" height="1600" alt="1000058150" src="https://github.com/user-attachments/assets/8545d9b1-b6fd-4da5-9b90-c8833471db8a" />

<h1>This is how you could wire them:</h1>
<img width="722" height="346" alt="image" src="https://github.com/user-attachments/assets/2c5ddabf-7e40-431a-9c96-3d3e9f45bf58" />



##  Software

-pianopy + synthiser

##  Demonstration

<>

<p align="center">
  <i>Video demonstration coming here!</i>
</p>

##  Current limitations

The instrument is fully functional, but there's still room for improvement:

- control of the volume by distance

## Future possibilities

- [ ] Add volume control through hand movements.
- [ ] Experiment with more complex musical interactions.
- [ ] Explore expanding the sensor setup.
- [ ] Make the instrument more portable.
      -possibly making it work without my laptop and with buzzers first

##  About the project

It's an opportunity to learn building something of my own, experimenting with hardware and combining technologies that I find cool

<p align="center">
  <b>Let's make some noise! </b>
  <b>WHOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOOO</b>
</p>
<img width="3072" height="4080" alt="IMG_20261107_223335284" src="https://github.com/user-attachments/assets/100cc7d5-b015-4d0b-9d8a-ee1648b53064" />
<img width="3072" height="4080" alt="IMG_20261107_130114874" src="https://github.com/user-attachments/assets/e4b0e150-cfeb-4167-9816-16a1c1806568" />
<img width="1138" height="823" alt="image (1)" src="https://github.com/user-attachments/assets/e832e822-9d9f-4ffa-9a6e-6757bb0a3d08" />
 

<img width="902" height="563" alt="journal2" src="https://github.com/user-attachments/assets/91075080-6a63-4239-bf4e-c3bf378076a3" />
<img width="629" height="533" alt="journal 2day" src="https://github.com/user-attachments/assets/62568c6c-51b1-43e0-999e-cb01208dae61" />
![Uploading 1000057473.jpg…]()

