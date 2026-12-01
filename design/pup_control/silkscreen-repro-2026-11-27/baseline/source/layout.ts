export const outline = [{"x": -18, "y": -8}, {"x": 18, "y": -8}, {"x": 18, "y": 8}, {"x": 6.25, "y": 8}, {"x": 6.25, "y": 5.9}, {"x": -0.25, "y": 5.9}, {"x": -0.25, "y": 8}, {"x": -11.5, "y": 8}, {"x": -11.5, "y": 0.8}, {"x": -18, "y": 0.8}];
// Functional routing repair: fixed board outline, SW1 and cable interfaces.
// Boost: L1 faces U2 SW; separate input and output capacitor rows.
// USB protection/limit, charge-program resistors, reset/CE and battery sensing are grouped by pin connectivity.
// End-guide bands come from the restored enclosure; fixed interfaces and net topology are preserved.
export const placement = {
  "SW1": {
    "pcbX": 3.0,
    "pcbY": 4.3,
    "layer": "top",
    "pcbRotation": 180
  },
  "J2": {
    "pcbX": 12.0,
    "pcbY": 2.96,
    "layer": "bottom",
    "pcbRotation": 180
  },
  "W_USB_P": {
    "pcbX": -15.5,
    "pcbY": -4.8,
    "layer": "bottom",
    "pcbRotation": 0
  },
  "W_USB_G": {
    "pcbX": -12.96,
    "pcbY": -4.8,
    "layer": "bottom",
    "pcbRotation": 0
  },
  "W_FAN_1": {
    "pcbX": -9.0,
    "pcbY": 5.35,
    "layer": "bottom",
    "pcbRotation": 0
  },
  "W_FAN_2": {
    "pcbX": -6.7,
    "pcbY": 5.35,
    "layer": "bottom",
    "pcbRotation": 0
  },
  "W_FAN_3": {
    "pcbX": -4.4,
    "pcbY": 5.35,
    "layer": "bottom",
    "pcbRotation": 0
  },
  "W_FAN_4": {
    "pcbX": -2.1000000000000005,
    "pcbY": 5.35,
    "layer": "bottom",
    "pcbRotation": 0
  },
  "W_NTC_1": {
    "pcbX": -9.7,
    "pcbY": 5.3,
    "layer": "top",
    "pcbRotation": 0
  },
  "W_NTC_2": {
    "pcbX": -7.5,
    "pcbY": 5.3,
    "layer": "top",
    "pcbRotation": 0
  },
  "TP_GND": {
    "pcbX": 10.0,
    "pcbY": 4.6,
    "layer": "top",
    "pcbRotation": 0
  },
  "TP_AON_2V8": {
    "pcbX": 11.6,
    "pcbY": 4.6,
    "layer": "top",
    "pcbRotation": 0
  },
  "TP_SWDIO": {
    "pcbX": 13.2,
    "pcbY": 4.6,
    "layer": "top",
    "pcbRotation": 0
  },
  "TP_SWCLK": {
    "pcbX": 14.8,
    "pcbY": 4.6,
    "layer": "top",
    "pcbRotation": 0
  },
  "TP_NRST": {
    "pcbX": 16.4,
    "pcbY": 4.6,
    "layer": "top",
    "pcbRotation": 0
  },
  "U15": {
    "pcbX": -1.5999999999999999,
    "pcbY": -1.7,
    "pcbRotation": 0,
    "layer": "top"
  },
  "R34": {
    "pcbX": -3.2,
    "pcbY": -6.85,
    "pcbRotation": 0,
    "layer": "top"
  },
  "C26": {
    "pcbX": -4.4,
    "pcbY": -0.7,
    "pcbRotation": 90,
    "layer": "bottom"
  },
  "U3": {
    "pcbX": 13.75,
    "pcbY": -4.25,
    "pcbRotation": 0,
    "layer": "bottom"
  },
  "C1": {
    "pcbX": 14.7,
    "pcbY": -3.8,
    "pcbRotation": 180,
    "layer": "top"
  },
  "C11": {
    "pcbX": 15.6,
    "pcbY": -6.35,
    "pcbRotation": 270,
    "layer": "top"
  },
  "C28": {
    "pcbX": 14.5,
    "pcbY": -5.4,
    "pcbRotation": 270,
    "layer": "top"
  },
  "U1": {
    "pcbX": -7.11,
    "pcbY": -4.15,
    "pcbRotation": 90,
    "layer": "bottom"
  },
  "C19": {
    "pcbX": -7.05,
    "pcbY": -0.7,
    "pcbRotation": 180,
    "layer": "bottom"
  },
  "C21": {
    "pcbX": -3.69,
    "pcbY": -6.15,
    "pcbRotation": 270,
    "layer": "bottom"
  },
  "R5": {
    "pcbX": -6.95,
    "pcbY": 7.1,
    "pcbRotation": 180,
    "layer": "bottom"
  },
  "R43": {
    "pcbX": -8.65,
    "pcbY": -7.1,
    "pcbRotation": 180,
    "layer": "bottom"
  },
  "R4": {
    "pcbX": -10.06,
    "pcbY": -4.7,
    "pcbRotation": 90,
    "layer": "bottom"
  },
  "R3": {
    "pcbX": -10.05,
    "pcbY": -1.65,
    "pcbRotation": 90,
    "layer": "bottom"
  },
  "C20": {
    "pcbX": -11.8,
    "pcbY": -7,
    "pcbRotation": 0,
    "layer": "bottom"
  },
  "C33": {
    "pcbX": -0.2,
    "pcbY": -6.4,
    "pcbRotation": 180,
    "layer": "top"
  },
  "L1": {
    "pcbX": -13.95,
    "pcbY": -1.55,
    "pcbRotation": 0,
    "layer": "top"
  },
  "U12": {
    "pcbX": -0.75,
    "pcbY": -5.7,
    "pcbRotation": 0,
    "layer": "bottom"
  },
  "C16": {
    "pcbX": 2.1,
    "pcbY": -5.8,
    "pcbRotation": 90,
    "layer": "bottom"
  },
  "C35": {
    "pcbX": 0.5,
    "pcbY": -2.35,
    "pcbRotation": 270,
    "layer": "bottom"
  },
  "C10": {
    "pcbX": -7.800000000000001,
    "pcbY": -6.800000000000001,
    "pcbRotation": 270,
    "layer": "top"
  },
  "U11": {
    "pcbX": -6.1,
    "pcbY": -0.8,
    "pcbRotation": 0,
    "layer": "top"
  },
  "C32": {
    "pcbX": -5.2,
    "pcbY": 6.25,
    "pcbRotation": 90,
    "layer": "top"
  },
  "R32": {
    "pcbX": -6.5,
    "pcbY": 3.0,
    "pcbRotation": 90,
    "layer": "top"
  },
  "C9": {
    "pcbX": -8.4,
    "pcbY": -0.6,
    "pcbRotation": 90,
    "layer": "top"
  },
  "U10": {
    "pcbX": -2.05,
    "pcbY": 1.0,
    "pcbRotation": 180,
    "layer": "bottom"
  },
  "R23": {
    "pcbX": 9.5,
    "pcbY": -1.1,
    "pcbRotation": 180,
    "layer": "top"
  },
  "R22": {
    "pcbX": -3.4,
    "pcbY": 3.8,
    "pcbRotation": 90,
    "layer": "top"
  },
  "C12": {
    "pcbX": -1.35,
    "pcbY": -2.8,
    "pcbRotation": 0,
    "layer": "bottom"
  },
  "C8": {
    "pcbX": -1.65,
    "pcbY": 4.9,
    "pcbRotation": 180,
    "layer": "top"
  },
  "Q3": {
    "pcbX": -5.8,
    "pcbY": 2.1,
    "pcbRotation": 90,
    "layer": "bottom"
  },
  "U5": {
    "pcbX": 14.35,
    "pcbY": -1.25,
    "pcbRotation": 0,
    "layer": "top"
  },
  "C3": {
    "pcbX": 14.6,
    "pcbY": 1.0,
    "pcbRotation": 180,
    "layer": "top"
  },
  "U9": {
    "pcbX": 10.25,
    "pcbY": -3.9,
    "pcbRotation": 270,
    "layer": "bottom"
  },
  "C18": {
    "pcbX": 10.6,
    "pcbY": -3.6,
    "pcbRotation": 90,
    "layer": "top"
  },
  "C7": {
    "pcbX": 8.0,
    "pcbY": -4.1,
    "pcbRotation": 0,
    "layer": "bottom"
  },
  "U13": {
    "pcbX": 3.05,
    "pcbY": 0.85,
    "pcbRotation": 180,
    "layer": "top"
  },
  "C25": {
    "pcbX": 3.0,
    "pcbY": 1.4000000000000001,
    "pcbRotation": 90,
    "layer": "bottom"
  },
  "U7": {
    "pcbX": 3.05,
    "pcbY": -3.55,
    "pcbRotation": 180,
    "layer": "top"
  },
  "C5": {
    "pcbX": 3.8,
    "pcbY": -6.75,
    "pcbRotation": 0,
    "layer": "top"
  },
  "U16": {
    "pcbX": 1.0,
    "pcbY": 2.5,
    "pcbRotation": 0,
    "layer": "bottom"
  },
  "C27": {
    "pcbX": -0.35,
    "pcbY": 3.3,
    "pcbRotation": 270,
    "layer": "top"
  },
  "U8": {
    "pcbX": 2.9,
    "pcbY": -2.05,
    "pcbRotation": 90,
    "layer": "bottom"
  },
  "C17": {
    "pcbX": 4.4,
    "pcbY": 1.4,
    "pcbRotation": 270,
    "layer": "bottom"
  },
  "C6": {
    "pcbX": 5.25,
    "pcbY": -3.1,
    "pcbRotation": 180,
    "layer": "bottom"
  },
  "U4": {
    "pcbX": 7.5,
    "pcbY": 1.55,
    "pcbRotation": 270,
    "layer": "top"
  },
  "C15": {
    "pcbX": 8.0,
    "pcbY": 6.24,
    "pcbRotation": 90,
    "layer": "top"
  },
  "C34": {
    "pcbX": 6.85,
    "pcbY": -3.2,
    "pcbRotation": 0,
    "layer": "top"
  },
  "C2": {
    "pcbX": 6.5,
    "pcbY": 1.0,
    "pcbRotation": 180,
    "layer": "bottom"
  },
  "U6": {
    "pcbX": 10.55,
    "pcbY": 1.6,
    "pcbRotation": 0,
    "layer": "top"
  },
  "C4": {
    "pcbX": 8.1,
    "pcbY": 3.97,
    "pcbRotation": 180,
    "layer": "top"
  },
  "Q2": {
    "pcbX": -9.5,
    "pcbY": 2.25,
    "pcbRotation": 0,
    "layer": "bottom"
  },
  "U2": {
    "pcbX": -10.15,
    "pcbY": -2.735,
    "pcbRotation": 0,
    "layer": "top"
  },
  "C22": {
    "pcbX": -9.7,
    "pcbY": 2.6,
    "pcbRotation": 90,
    "layer": "top"
  },
  "C24": {
    "pcbX": -10.35,
    "pcbY": -5.55,
    "pcbRotation": 270,
    "layer": "top"
  },
  "C23": {
    "pcbX": -5.7,
    "pcbY": -6.2,
    "pcbRotation": 270,
    "layer": "top"
  },
  "R6": {
    "pcbX": -8,
    "pcbY": -4.35,
    "pcbRotation": 90,
    "layer": "top"
  },
  "U14": {
    "pcbX": -15.2,
    "pcbY": -1.0,
    "pcbRotation": 0,
    "layer": "bottom"
  },
  "C29": {
    "pcbX": -13.25,
    "pcbY": -2.25,
    "pcbRotation": 90,
    "layer": "bottom"
  },
  "R35": {
    "pcbX": -14.95,
    "pcbY": -7.0,
    "pcbRotation": 180,
    "layer": "bottom"
  },
  "C30": {
    "pcbX": -11.55,
    "pcbY": -2.2,
    "pcbRotation": 90,
    "layer": "bottom"
  },
  "R36": {
    "pcbX": -14.8,
    "pcbY": -7.2,
    "pcbRotation": 180,
    "layer": "top"
  },
  "C13": {
    "pcbX": -15.2,
    "pcbY": -2.7,
    "pcbRotation": 0,
    "layer": "bottom"
  },
  "C14": {
    "pcbX": -12.5,
    "pcbY": 0.2,
    "pcbRotation": 180,
    "layer": "bottom"
  },
  "C31": {
    "pcbX": 4.9,
    "pcbY": -4.75,
    "pcbRotation": 0,
    "layer": "bottom"
  },
  "R40": {
    "pcbX": 4.1,
    "pcbY": -6.3,
    "pcbRotation": 0,
    "layer": "bottom"
  },
  "R42": {
    "pcbX": -10.9,
    "pcbY": -0.15,
    "pcbRotation": 90,
    "layer": "top"
  },
  "R9": {
    "pcbX": 12.9,
    "pcbY": -5.15,
    "pcbRotation": 90,
    "layer": "top"
  },
  "R38": {
    "pcbX": 15.2,
    "pcbY": 5.7,
    "pcbRotation": 0,
    "layer": "top"
  },
  "R41": {
    "pcbX": 3.3,
    "pcbY": 3.45,
    "pcbRotation": 0,
    "layer": "bottom"
  },
  "R14": {
    "pcbX": -10.600000000000001,
    "pcbY": 5.4,
    "pcbRotation": 270,
    "layer": "bottom"
  },
  "R25": {
    "pcbX": -3.35,
    "pcbY": -3.15,
    "pcbRotation": 0,
    "layer": "bottom"
  },
  "R21": {
    "pcbX": -1.7,
    "pcbY": 3.3,
    "pcbRotation": 90,
    "layer": "top"
  },
  "R39": {
    "pcbX": 13.5,
    "pcbY": 2.65,
    "pcbRotation": 270,
    "layer": "top"
  },
  "R33": {
    "pcbX": -7.2,
    "pcbY": 6.5,
    "pcbRotation": 0,
    "layer": "top"
  },
  "R31": {
    "pcbX": 1.05,
    "pcbY": 4.6,
    "pcbRotation": 180,
    "layer": "bottom"
  },
  "R16": {
    "pcbX": 12.4,
    "pcbY": 1.5,
    "pcbRotation": 90,
    "layer": "top"
  },
  "R27": {
    "pcbX": -1.85,
    "pcbY": 6.05,
    "pcbRotation": 180,
    "layer": "top"
  },
  "R37": {
    "pcbX": -3.4,
    "pcbY": 6.9,
    "pcbRotation": 90,
    "layer": "top"
  },
  "R10": {
    "pcbX": 11.7,
    "pcbY": 5.7,
    "pcbRotation": 0,
    "layer": "top"
  },
  "R19": {
    "pcbX": 10.8,
    "pcbY": -6.75,
    "pcbRotation": 90,
    "layer": "bottom"
  },
  "R24": {
    "pcbX": 6.8999999999999995,
    "pcbY": 5.8,
    "pcbRotation": 90,
    "layer": "bottom"
  },
  "R18": {
    "pcbX": 8.85,
    "pcbY": -6.4,
    "pcbRotation": 180,
    "layer": "bottom"
  },
  "R17": {
    "pcbX": 9.05,
    "pcbY": -2.9,
    "pcbRotation": 90,
    "layer": "top"
  },
  "R15": {
    "pcbX": 6.35,
    "pcbY": -6.4,
    "pcbRotation": 0,
    "layer": "bottom"
  },
  "R8": {
    "pcbX": 5.45,
    "pcbY": -5.0,
    "pcbRotation": 90,
    "layer": "top"
  },
  "R26": {
    "pcbX": -12.3,
    "pcbY": -6.8,
    "pcbRotation": 0,
    "layer": "top"
  },
  "R29": {
    "pcbX": -4.1,
    "pcbY": 6.75,
    "pcbRotation": 180,
    "layer": "bottom"
  },
  "R30": {
    "pcbX": 8.05,
    "pcbY": -5.65,
    "pcbRotation": 90,
    "layer": "top"
  },
  "R20": {
    "pcbX": 3.1,
    "pcbY": 4.7,
    "pcbRotation": 0,
    "layer": "bottom"
  },
  "R28": {
    "pcbX": -2.0,
    "pcbY": 6.75,
    "pcbRotation": 0,
    "layer": "bottom"
  },
  "R13": {
    "pcbX": -9.7,
    "pcbY": -0.5,
    "pcbRotation": 90,
    "layer": "top"
  },
  "R7": {
    "pcbX": -6.3,
    "pcbY": -3.275,
    "pcbRotation": 0,
    "layer": "top"
  }
} as const;
export const interfaces = [
  {
    "ref": "W_USB_P",
    "net": "RAW_VBUS",
    "hole": true,
    "width": 1.5,
    "height": 1.2,
    "section": "USB input"
  },
  {
    "ref": "W_USB_G",
    "net": "GND",
    "hole": true,
    "width": 1.5,
    "height": 1.2,
    "section": "USB input"
  },
  {
    "ref": "W_FAN_1",
    "net": "BOOST_OUT",
    "hole": false,
    "width": 1.7,
    "height": 1.5,
    "section": "Fan output"
  },
  {
    "ref": "W_FAN_2",
    "net": "GND",
    "hole": false,
    "width": 1.7,
    "height": 1.5,
    "section": "Fan output"
  },
  {
    "ref": "W_FAN_3",
    "net": "FG",
    "hole": false,
    "width": 1.7,
    "height": 1.5,
    "section": "Fan output"
  },
  {
    "ref": "W_FAN_4",
    "net": null,
    "hole": false,
    "width": 1.7,
    "height": 1.5,
    "section": "Fan output"
  },
  {
    "ref": "W_NTC_1",
    "net": "TEMP_SENSE",
    "hole": false,
    "width": 1.5,
    "height": 1.2,
    "section": "Temperature"
  },
  {
    "ref": "W_NTC_2",
    "net": "GND",
    "hole": false,
    "width": 1.5,
    "height": 1.2,
    "section": "Temperature"
  },
  {
    "ref": "TP_GND",
    "net": "GND",
    "hole": false,
    "width": 1,
    "height": 1,
    "section": "Programming"
  },
  {
    "ref": "TP_AON_2V8",
    "net": "AON_2V8",
    "hole": false,
    "width": 1,
    "height": 1,
    "section": "MCU and power"
  },
  {
    "ref": "TP_SWDIO",
    "net": "SWDIO",
    "hole": false,
    "width": 1,
    "height": 1,
    "section": "Programming"
  },
  {
    "ref": "TP_SWCLK",
    "net": "SWCLK",
    "hole": false,
    "width": 1,
    "height": 1,
    "section": "Programming"
  },
  {
    "ref": "TP_NRST",
    "net": "NRST",
    "hole": false,
    "width": 1,
    "height": 1,
    "section": "Programming"
  }
] as const;

// Component-body reservations: existing shell end guides, not a copper exclusion.
export const retentionBands = [
  { xMin: -18, xMax: -16.5, yMin: -7.5, yMax: 3.5 },
  { xMin: 16.5, xMax: 18, yMin: -7.5, yMax: 3.5 },
] as const;
