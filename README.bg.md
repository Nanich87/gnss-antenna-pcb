# GNSS Antenna PCB

<a href="README.bg.md"><img src="https://img.shields.io/badge/%D0%91%D1%8A%D0%BB%D0%B3%D0%B0%D1%80%D1%81%D0%BA%D0%B8-2b7de9?style=for-the-badge" alt="Български" /></a>
<a href="README.md"><img src="https://img.shields.io/badge/English-6b7685?style=for-the-badge" alt="English" /></a>

Кръгла платка с диаметър 120 mm, която събира в корпус на GNSS антена AT101 RTK приемник u-blox ZED-F9P, Raspberry Pi Pico, Bluetooth модул HC-05 и LiPo батерия със зарядно и повишаващ преобразувател. Проектирана е в EasyEDA; включени са схемата и платката от EasyEDA и готовите за поръчка Gerber файлове.

![EasyEDA](https://img.shields.io/badge/EasyEDA-6.5.1-1f6feb) ![PCB](https://img.shields.io/badge/PCB-%C3%98120%20mm%2C%202%20layers-2e7d32) ![u-blox](https://img.shields.io/badge/u--blox-ZED--F9P-0b5394) ![License](https://img.shields.io/badge/license-MIT-f2a900)

<table>
  <tr>
    <td align="center"><img src="images/pcb/pcb-top.png" alt="Платката отгоре" width="360" /></td>
    <td align="center"><img src="images/pcb/pcb-bottom.png" alt="Платката отдолу" width="360" /></td>
  </tr>
  <tr>
    <td align="center">Отгоре</td>
    <td align="center">Отдолу</td>
  </tr>
</table>

## Съдържание

- [Части](#части)
- [Платката](#платката)
- [Свързване](#свързване)
- [Софтуер](#софтуер)
- [Поръчка на платката](#поръчка-на-платката)
- [Подробности за частите](#подробности-за-частите)
- [Структура на хранилището](#структура-на-хранилището)
- [Лиценз](#лиценз)

## Части

<table>
  <tr>
    <td align="center"><img src="images/parts/zed-f9p.jpg" alt="Платка u-blox ZED-F9P" width="150" /></td>
    <td align="center"><img src="images/parts/gnss-antenna.jpg" alt="GNSS антена MultiPatch" width="150" /></td>
    <td align="center"><img src="images/parts/raspberry-pi-pico.jpg" alt="Raspberry Pi Pico" width="150" /></td>
    <td align="center"><img src="images/parts/hc-05.jpg" alt="HC-05" width="150" /></td>
  </tr>
  <tr>
    <td align="center">Платка u-blox ZED-F9P</td>
    <td align="center">GNSS антена MultiPatch</td>
    <td align="center">Raspberry Pi Pico</td>
    <td align="center">Bluetooth HC-05</td>
  </tr>
  <tr>
    <td align="center"><img src="images/parts/tp4056.jpg" alt="TP4056" width="150" /></td>
    <td align="center"><img src="images/parts/dm31-10w05s-dc-dc.jpg" alt="DM31-10W05S" width="150" /></td>
    <td align="center"><img src="images/parts/at101-enclosure.jpg" alt="Корпус AT101" width="150" /></td>
    <td></td>
  </tr>
  <tr>
    <td align="center">Зарядно TP4056</td>
    <td align="center">Повишаващ преобразувател DM31-10W05S</td>
    <td align="center">Корпус AT101</td>
    <td></td>
  </tr>
</table>

| Част | Роля |
|---|---|
| Платка u-blox ZED-F9P | Многочестотен RTK GNSS приемник |
| Антена MultiPatch за GPS L1/L2/L5, GLONASS G1/G2, BeiDou, Galileo | Антена, 55 × 55 mm, кабел с UF.L (IPEX) |
| Raspberry Pi Pico | Микроконтролер |
| HC-05 | Bluetooth модул за серийна връзка |
| TP4056 | Модул за зареждане на LiPo |
| DM31-10W05S | DC-DC повишаващ преобразувател |
| LiPo батерия 3,7 V | Захранване |
| Корпус AT101 GPS shell | Кутия |

## Платката

| | |
|---|---|
| Форма | Кръгла, Ø120 mm |
| Слоеве | 2 (мед отгоре и отдолу, спояваща маска от двете страни, надписи отгоре) |
| Закрепване | 4 отвора и един по-голям отвор горе |
| Програма | EasyEDA 6.5.1, Gerber файлове от 20.05.2022 |
| GND изводи | Термични връзки: празнина 0,5 mm, 4 спици по 0,4 mm |

Места за части и изводи отгоре, според надписите на платката:

| Надпис | Какво се слага там |
|---|---|
| `u-blox`, `GPS` | Платката ZED-F9P, гребен 2 × 7 (2,54 mm) |
| `GY-GPSV3` | 4-изводен гребен за GPS модул GY-GPSV3 |
| `PICO` (`U2`) | Raspberry Pi Pico |
| `HC-05`, `KEY` | Bluetooth модул HC-05 и неговият извод KEY |
| `TP4056` (`B+`, `B-`, `OUT+`, `OUT-`, `+IN`, `-IN`) | Модулът за зареждане |
| `DC-DC` (`VIN+`, `VIN-`, `VOUT+`, `VOUT-`) | Повишаващият преобразувател |
| `BATTERY` (`B+`, `B-`) | LiPo батерията |
| `SWITCH` | Ключ за захранването |
| `CHARGE` (`+`, `-`) | Вход за зареждане |
| `3.3V`, `SDA`, `SCL`, `GND` | I2C гребен |
| `3.3V` | Контролна точка 3,3 V |

### Термични връзки

GND изводите са свързани с медната запълнка с тънки спици, затова загряват бързо и лесно се запояват. В оригиналния експорт от EasyEDA спиците бяха широки около 0,85 mm, а празнината 0,25 mm, и запълнката отнемаше твърде много топлина. През 2026 г. празнината около всеки GND извод е разширена на 0,5 mm, а спиците са стеснени на 0,4 mm, и на двата слоя, със скрипта [`tools/widen-thermal-relief.py`](tools/widen-thermal-relief.py). Скриптът само маха мед около GND изводите, затова не може да направи късо съединение.

<table>
  <tr>
    <td align="center"><img src="images/pcb/thermal-relief-before.png" alt="Преди: празнина 0,25 mm, спици ~0,85 mm" width="260" /></td>
    <td align="center"><img src="images/pcb/thermal-relief-after.png" alt="След: празнина 0,5 mm, спици 0,4 mm" width="260" /></td>
  </tr>
  <tr>
    <td align="center">Преди: празнина 0,25 mm, спици ~0,85 mm</td>
    <td align="center">След: празнина 0,5 mm, спици 0,4 mm</td>
  </tr>
</table>

Ако експортирате Gerber файловете от EasyEDA наново, пуснете скрипта върху тях:

```sh
python3 tools/widen-thermal-relief.py easyeda/PCB_GPS.json gerber
```

[`easyeda/PCB_GPS.json`](easyeda/PCB_GPS.json) е файлът на платката в EasyEDA; скриптът чете от него местата на GND изводите.

Платката в EasyEDA, с медната запълнка в червено (екранна снимка отпреди промяната на термичните връзки):

![Платката в EasyEDA](images/pcb/easyeda-layout.png "Платката в EasyEDA")

## Свързване

По мрежите във файловете от EasyEDA (схема [`easyeda/GPS.json`](easyeda/GPS.json), платка [`easyeda/PCB_GPS.json`](easyeda/PCB_GPS.json)). Номерата на изводите са физическите изводи на Raspberry Pi Pico.

```
 LiPo ── TP4056 ── SWITCH ── DC-DC ──► 5 V ──┬── Pico VBUS
          ▲                                  ├── платката ZED-F9P
       CHARGE                                └── гребенът GY-GPSV3
                     Pico 3V3(OUT) ──► HC-05, извод 3.3V

 ZED-F9P / GY-GPSV3 ◄── UART0 ──► Pico ◄── UART1 ──► HC-05 Bluetooth
                                    └──── I2C1 ────► гребен SDA/SCL
```

| Сигнал | Raspberry Pi Pico | Свързан с |
|---|---|---|
| UART на приемника | извод 21, GP16 (UART0 TX) | гребен `GPS` извод 11, `GY-GPSV3` извод 3 |
| UART на приемника | извод 22, GP17 (UART0 RX) | гребен `GPS` извод 13, `GY-GPSV3` извод 2 |
| UART на Bluetooth | извод 6, GP4 (UART1 TX) | HC-05 извод 2 (RXD) |
| UART на Bluetooth | извод 7, GP5 (UART1 RX) | HC-05 извод 1 (TXD) |
| I2C | извод 24, GP18 (I2C1 SDA) | площадка `SDA` |
| I2C | извод 25, GP19 (I2C1 SCL) | площадка `SCL` |
| 5 V | извод 40, VBUS | DC-DC `VOUT+`, гребен `GPS` извод 2, `GY-GPSV3` извод 4 |
| 3,3 V | извод 36, 3V3(OUT) | HC-05 извод 12 (VCC), площадка `3.3V` |
| GND | изводи 3, 8, 13, 18, 23, 28, 38 | Медната запълнка: `GPS` извод 1, `GY-GPSV3` извод 1, HC-05 изводи 13 и 21, TP4056, DC-DC, `CHARGE` − |

Захранване:

| От | Към |
|---|---|
| `BATTERY` + / − | TP4056 `B+` / `B-` |
| `CHARGE` + | TP4056 `+IN` |
| TP4056 `OUT+` | `SWITCH` |
| `SWITCH` | DC-DC `VIN+` |
| HC-05 извод 34 (KEY) | площадка `KEY` |

## Софтуер

[`firmware/main.py`](firmware/main.py) е програма на MicroPython за Pico, която превръща платката в Bluetooth GNSS приемник. Препраща всичко, което ZED-F9P изпраща (NMEA, UBX), към HC-05, а всичко, което пристига по Bluetooth (RTCM корекции, UBX команди), обратно към приемника. Така приложение на телефона, например SW Maps или Lefebure NTRIP Client, може да го ползва като Bluetooth GPS и да му праща NTRIP корекции за RTK. Светодиодът на Pico мига, докато минават данни.

> Софтуерът е написан през 2026 г. за тази платка и е проверен със симулация, но още не и на истински хардуер.

Двете серийни връзки работят на **115200 бода**. Модулите идват с други скорости, затова ги настройте веднъж:

1. **ZED-F9P:** в u-center задайте 115200 бода за UART1 и запишете настройките в приемника.
2. **HC-05:** при изключена платка свържете площадката `KEY` с площадката `3.3V` с проводник и включете; HC-05 тръгва в режим за AT команди. Пуснете [`firmware/hc05_setup.py`](firmware/hc05_setup.py), който задава скорост 115200 и Bluetooth име `GNSS-ZED-F9P`. После изключете и махнете проводника.

Инсталиране:

1. Запишете [MicroPython за Raspberry Pi Pico](https://micropython.org/download/RPI_PICO/): задръжте BOOTSEL, включете USB кабела и копирайте файла `.uf2` на устройството, което се появи.
2. Копирайте програмата, например с [mpremote](https://docs.micropython.org/en/latest/reference/mpremote.html) или Thonny:

```sh
mpremote run firmware/hc05_setup.py     # веднъж, с KEY свързан към 3.3V
mpremote cp firmware/main.py :main.py   # стартира сам при включване
```

Скоростите са в началото на `main.py` (`GNSS_BAUD_RATE`, `BLUETOOTH_BAUD_RATE`), ако предпочитате други.

## Поръчка на платката

1. Архивирайте в zip съдържанието на папката [`gerber`](gerber).
2. Качете архива при производител на платки, например JLCPCB. Вижте и ръководството на EasyEDA: [Order PCB](https://docs.easyeda.com/en/PCB/Order-PCB).
3. Изберете 2 слоя. Производителят взима размера, 120 × 120 mm, от контура на платката.

| Файл | Слой |
|---|---|
| `Gerber_TopLayer.GTL` | Мед отгоре |
| `Gerber_BottomLayer.GBL` | Мед отдолу |
| `Gerber_TopSolderMaskLayer.GTS` | Спояваща маска отгоре |
| `Gerber_BottomSolderMaskLayer.GBS` | Спояваща маска отдолу |
| `Gerber_TopSilkscreenLayer.GTO` | Надписи отгоре |
| `Gerber_TopPasteMaskLayer.GTP` | Маска за паста отгоре |
| `Gerber_BoardOutlineLayer.GKO` | Контур на платката |
| `Gerber_MechanicalLayer.GML` | Механичен слой |
| `Drill_PTH_Through.DRL` | Метализирани отвори |
| `Drill_NPTH_Through.DRL` | Неметализирани отвори |

## Подробности за частите

### Платка u-blox ZED-F9P

- Вграден нискошумов стабилизатор 3,3 V
- Интерфейси USB, I2C (SDA, SCL), SPI и 2 UART (TX, RX)
- UF.L (IPEX) конектори за антена в края на платката
- Светодиоди за time pulse, GEO и RTK (с извод за всеки)
- Батерия за поддържане на паметта
- 14 отвора със стъпка 2,54 mm
- 35 × 23 mm без SMA конектора, 4 g
- Работи с u-center, програмата на u-blox за настройка и проверка

### Високоточна GNSS антена MultiPatch

| | |
|---|---|
| Честоти | GPS L1/L2/L5, GLONASS G1/G2, Galileo E1/E2/E5A/E5B/E6, BeiDou B1/B1-2/B2/B3 |
| Усилване | 38 dB |
| Кабел | 20 cm, конектор UF.L (IPEX) |
| Размер, тегло | 55 × 55 mm, 85 g |
| Температура | от −40 до +85 °C |
| Други | Предназначена за вграждане, отговаря на RoHS |

## Структура на хранилището

```
├── easyeda/          GPS.json (схема) и PCB_GPS.json (платка), файлове от EasyEDA Standard
├── firmware/         main.py (Bluetooth мост) и hc05_setup.py, MicroPython за Pico
├── gerber/           Gerber файлове и файлове за пробиване за поръчка на платката
├── tools/            widen-thermal-relief.py
├── images/
│   ├── pcb/          Изображения на платката (отгоре, отдолу) и проектът в EasyEDA
│   └── parts/        Снимки на частите
├── LICENSE
├── README.md         Английска версия
└── README.bg.md      Този файл
```

Изображенията на платката в `images/pcb` са генерирани от Gerber файловете.

## Лиценз

[MIT](LICENSE)
