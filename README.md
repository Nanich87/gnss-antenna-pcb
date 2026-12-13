# GNSS Antenna PCB

<a href="README.bg.md"><img src="https://img.shields.io/badge/%D0%91%D1%8A%D0%BB%D0%B3%D0%B0%D1%80%D1%81%D0%BA%D0%B8-6b7685?style=for-the-badge" alt="Български" /></a>
<a href="README.md"><img src="https://img.shields.io/badge/English-2b7de9?style=for-the-badge" alt="English" /></a>

A round PCB, 120 mm across, that fits a u-blox ZED-F9P RTK receiver, a Raspberry Pi Pico, an HC-05 Bluetooth module and a LiPo battery with its charger and boost converter inside an AT101 GNSS antenna enclosure. Designed in EasyEDA; the EasyEDA schematic and PCB and the Gerber files ready to order are all included.

![EasyEDA](https://img.shields.io/badge/EasyEDA-6.5.1-1f6feb) ![PCB](https://img.shields.io/badge/PCB-%C3%98120%20mm%2C%202%20layers-2e7d32) ![u-blox](https://img.shields.io/badge/u--blox-ZED--F9P-0b5394) ![License](https://img.shields.io/badge/license-MIT-f2a900)

<table>
  <tr>
    <td align="center"><img src="images/pcb/pcb-top.png" alt="PCB, top" width="360" /></td>
    <td align="center"><img src="images/pcb/pcb-bottom.png" alt="PCB, bottom" width="360" /></td>
  </tr>
  <tr>
    <td align="center">Top</td>
    <td align="center">Bottom</td>
  </tr>
</table>

## Contents

- [Parts](#parts)
- [The board](#the-board)
- [Wiring](#wiring)
- [Firmware](#firmware)
- [Ordering the PCB](#ordering-the-pcb)
- [Part details](#part-details)
- [Repository layout](#repository-layout)
- [License](#license)

## Parts

<table>
  <tr>
    <td align="center"><img src="images/parts/zed-f9p.jpg" alt="u-blox ZED-F9P board" width="150" /></td>
    <td align="center"><img src="images/parts/gnss-antenna.jpg" alt="MultiPatch GNSS antenna" width="150" /></td>
    <td align="center"><img src="images/parts/raspberry-pi-pico.jpg" alt="Raspberry Pi Pico" width="150" /></td>
    <td align="center"><img src="images/parts/hc-05.jpg" alt="HC-05" width="150" /></td>
  </tr>
  <tr>
    <td align="center">u-blox ZED-F9P board</td>
    <td align="center">MultiPatch GNSS antenna</td>
    <td align="center">Raspberry Pi Pico</td>
    <td align="center">HC-05 Bluetooth</td>
  </tr>
  <tr>
    <td align="center"><img src="images/parts/tp4056.jpg" alt="TP4056" width="150" /></td>
    <td align="center"><img src="images/parts/dm31-10w05s-dc-dc.jpg" alt="DM31-10W05S" width="150" /></td>
    <td align="center"><img src="images/parts/at101-enclosure.jpg" alt="AT101 enclosure" width="150" /></td>
    <td></td>
  </tr>
  <tr>
    <td align="center">TP4056 charger</td>
    <td align="center">DM31-10W05S boost converter</td>
    <td align="center">AT101 enclosure</td>
    <td></td>
  </tr>
</table>

| Part | Role |
|---|---|
| u-blox ZED-F9P board | Multi-band RTK GNSS receiver |
| GPS L1/L2/L5, GLONASS G1/G2, BeiDou, Galileo MultiPatch antenna | Antenna, 55 × 55 mm, UF.L (IPEX) cable |
| Raspberry Pi Pico | Microcontroller |
| HC-05 | Bluetooth serial module |
| TP4056 | LiPo charging module |
| DM31-10W05S | DC-DC boost converter |
| 3.7 V LiPo battery | Power |
| AT101 GPS shell | Enclosure |

## The board

| | |
|---|---|
| Shape | Round, Ø120 mm |
| Layers | 2 (copper top and bottom, solder mask both sides, silkscreen on top) |
| Mounting | 4 holes, plus a larger hole at the top |
| Tool | EasyEDA 6.5.1, Gerber files exported on 2022-05-20 |
| GND pads | Thermal relief: 0.5 mm gap, 4 spokes of 0.4 mm |

Footprints and connectors on the top side, as labelled on the silkscreen:

| Label | What goes there |
|---|---|
| `u-blox`, `GPS` | ZED-F9P board, 2 × 7 header (2.54 mm) |
| `GY-GPSV3` | 4-pin header for a GY-GPSV3 GPS module |
| `PICO` (`U2`) | Raspberry Pi Pico |
| `HC-05`, `KEY` | HC-05 Bluetooth module and its KEY pin |
| `TP4056` (`B+`, `B-`, `OUT+`, `OUT-`, `+IN`, `-IN`) | Charging module |
| `DC-DC` (`VIN+`, `VIN-`, `VOUT+`, `VOUT-`) | Boost converter |
| `BATTERY` (`B+`, `B-`) | LiPo battery |
| `SWITCH` | Power switch |
| `CHARGE` (`+`, `-`) | Charging input |
| `3.3V`, `SDA`, `SCL`, `GND` | I2C header |
| `3.3V` | 3.3 V test point |

### Thermal relief

The GND pads connect to the copper pour through thin spokes, so they heat up quickly and are easy to solder. In the original EasyEDA export the spokes were about 0.85 mm wide with a 0.25 mm gap, which sank too much heat. In 2026 the gap around every GND pad was widened to 0.5 mm and the spokes narrowed to 0.4 mm, on both layers, with [`tools/widen-thermal-relief.py`](tools/widen-thermal-relief.py). The script only removes copper around GND pads, so it can't create a short.

<table>
  <tr>
    <td align="center"><img src="images/pcb/thermal-relief-before.png" alt="Before: 0.25 mm gap, ~0.85 mm spokes" width="260" /></td>
    <td align="center"><img src="images/pcb/thermal-relief-after.png" alt="After: 0.5 mm gap, 0.4 mm spokes" width="260" /></td>
  </tr>
  <tr>
    <td align="center">Before: 0.25 mm gap, ~0.85 mm spokes</td>
    <td align="center">After: 0.5 mm gap, 0.4 mm spokes</td>
  </tr>
</table>

If you export the Gerber files from EasyEDA again, run the script on them:

```sh
python3 tools/widen-thermal-relief.py easyeda/PCB_GPS.json gerber
```

[`easyeda/PCB_GPS.json`](easyeda/PCB_GPS.json) is the EasyEDA PCB file; the script reads the GND pad positions from it.

The EasyEDA layout, with the copper pour shown in red (a screenshot from before the thermal-relief change):

![EasyEDA layout](images/pcb/easyeda-layout.png "EasyEDA layout")

## Wiring

From the nets in the EasyEDA files ([`easyeda/GPS.json`](easyeda/GPS.json) schematic, [`easyeda/PCB_GPS.json`](easyeda/PCB_GPS.json) PCB). Pin numbers are the Raspberry Pi Pico's physical pins.

```
 LiPo ── TP4056 ── SWITCH ── DC-DC boost ──► 5 V ──┬── Pico VBUS
          ▲                                        ├── ZED-F9P board
       CHARGE                                      └── GY-GPSV3 header
                     Pico 3V3(OUT) ──► HC-05, 3.3V pad

 ZED-F9P / GY-GPSV3 ◄── UART0 ──► Pico ◄── UART1 ──► HC-05 Bluetooth
                                    └──── I2C1 ────► SDA/SCL header
```

| Signal | Raspberry Pi Pico | Connected to |
|---|---|---|
| Receiver UART | pin 21, GP16 (UART0 TX) | `GPS` header pin 11, `GY-GPSV3` pin 3 |
| Receiver UART | pin 22, GP17 (UART0 RX) | `GPS` header pin 13, `GY-GPSV3` pin 2 |
| Bluetooth UART | pin 6, GP4 (UART1 TX) | HC-05 pin 2 (RXD) |
| Bluetooth UART | pin 7, GP5 (UART1 RX) | HC-05 pin 1 (TXD) |
| I2C | pin 24, GP18 (I2C1 SDA) | `SDA` pad |
| I2C | pin 25, GP19 (I2C1 SCL) | `SCL` pad |
| 5 V | pin 40, VBUS | DC-DC `VOUT+`, `GPS` header pin 2, `GY-GPSV3` pin 4 |
| 3.3 V | pin 36, 3V3(OUT) | HC-05 pin 12 (VCC), `3.3V` pad |
| GND | pins 3, 8, 13, 18, 23, 28, 38 | Ground pour: `GPS` pin 1, `GY-GPSV3` pin 1, HC-05 pins 13 and 21, TP4056, DC-DC, `CHARGE` − |

Power path:

| From | To |
|---|---|
| `BATTERY` + / − | TP4056 `B+` / `B-` |
| `CHARGE` + | TP4056 `+IN` |
| TP4056 `OUT+` | `SWITCH` |
| `SWITCH` | DC-DC `VIN+` |
| HC-05 pin 34 (KEY) | `KEY` pad |

## Firmware

[`firmware/main.py`](firmware/main.py) is a MicroPython program for the Pico that turns the board into a Bluetooth GNSS receiver. It forwards everything the ZED-F9P sends (NMEA, UBX) to the HC-05, and everything that arrives over Bluetooth (RTCM corrections, UBX commands) back to the receiver. A phone app such as SW Maps or Lefebure NTRIP Client can then use it as a Bluetooth GPS and send it NTRIP corrections for RTK. The Pico's LED blinks while data flows.

> The firmware was written in 2026 for this board and checked with a simulation, but not yet on real hardware.

Both serial links run at **115200 baud**. The modules ship at other speeds, so set them once:

1. **ZED-F9P:** in u-center, set UART1 to 115200 baud, and save the configuration to the receiver.
2. **HC-05:** with the board off, connect the `KEY` pad to the `3.3V` pad with a wire and power on; the HC-05 starts in AT command mode. Run [`firmware/hc05_setup.py`](firmware/hc05_setup.py), which sets the speed to 115200 and the Bluetooth name to `GNSS-ZED-F9P`. Then power off and remove the wire.

To install:

1. Flash [MicroPython for the Raspberry Pi Pico](https://micropython.org/download/RPI_PICO/): hold BOOTSEL, plug in USB and copy the `.uf2` file to the drive that appears.
2. Copy the program, for example with [mpremote](https://docs.micropython.org/en/latest/reference/mpremote.html) or Thonny:

```sh
mpremote run firmware/hc05_setup.py     # once, with KEY connected to 3.3V
mpremote cp firmware/main.py :main.py   # starts automatically at power-on
```

The speeds are at the top of `main.py` (`GNSS_BAUD_RATE`, `BLUETOOTH_BAUD_RATE`), if you prefer others.

## Ordering the PCB

1. Zip the contents of the [`gerber`](gerber) folder.
2. Upload the zip to a PCB maker, for example JLCPCB. See also EasyEDA's guide: [Order PCB](https://docs.easyeda.com/en/PCB/Order-PCB).
3. Choose 2 layers. The maker reads the size, 120 × 120 mm, from the board outline.

| File | Layer |
|---|---|
| `Gerber_TopLayer.GTL` | Top copper |
| `Gerber_BottomLayer.GBL` | Bottom copper |
| `Gerber_TopSolderMaskLayer.GTS` | Top solder mask |
| `Gerber_BottomSolderMaskLayer.GBS` | Bottom solder mask |
| `Gerber_TopSilkscreenLayer.GTO` | Top silkscreen |
| `Gerber_TopPasteMaskLayer.GTP` | Top paste mask |
| `Gerber_BoardOutlineLayer.GKO` | Board outline |
| `Gerber_MechanicalLayer.GML` | Mechanical layer |
| `Drill_PTH_Through.DRL` | Plated holes |
| `Drill_NPTH_Through.DRL` | Non-plated holes |

## Part details

### u-blox ZED-F9P board

- On-board low-noise 3.3 V voltage regulator
- USB, I2C (SDA, SCL), SPI and 2 UART (TX, RX) interfaces
- UF.L (IPEX) edge antenna connectors
- Time pulse, GEO and RTK LEDs (a pin for each LED)
- Backup battery
- 14 holes with 2.54 mm pitch
- 35 × 23 mm without the SMA connector, 4 g
- Works with u-center, u-blox's evaluation software

### MultiPatch high-precision GNSS antenna

| | |
|---|---|
| Bands | GPS L1/L2/L5, GLONASS G1/G2, Galileo E1/E2/E5A/E5B/E6, BeiDou B1/B1-2/B2/B3 |
| Gain | 38 dB |
| Cable | 20 cm, UF.L (IPEX) connector |
| Size, weight | 55 × 55 mm, 85 g |
| Temperature | −40 to +85 °C |
| Other | Designed for integration, RoHS compliant |

## Repository layout

```
├── easyeda/          GPS.json (schematic) and PCB_GPS.json (PCB), EasyEDA Standard files
├── firmware/         main.py (Bluetooth bridge) and hc05_setup.py, MicroPython for the Pico
├── gerber/           Gerber and drill files for ordering the PCB
├── tools/            widen-thermal-relief.py
├── images/
│   ├── pcb/          Board renders (top, bottom) and the EasyEDA layout
│   └── parts/        Photos of the parts
├── LICENSE
├── README.md         This file
└── README.bg.md      Bulgarian version
```

The PCB renders in `images/pcb` were made from the Gerber files.

## License

[MIT](LICENSE)
