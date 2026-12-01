Product Definition

Usage

Press the two front paws down onto the cup rim from above the cup opening, so that the flexible paw pads respectively contact the cup rim and the outer cup wall.
Confirm that the body hangs outside the cup wall, that the mouth is above the inner edge of the cup, and that it does not block the main drinking area.
Long-press the back button for 1.5 seconds to power on; it blows only at full speed, single setting; a short press does not switch fan speed.
After cooling is complete, long-press to power off and lift the product upward. When charging, remove the product from the cup and insert the USB-C cable into the bottom of the rear.

Key Dimensions and Defaults

Compatible cup opening diameter: 60–100 mm; auxiliary design cup: 80 mm. The 80 mm reference cup is retained as an independent CAD scene reference and does not enter the manufacturing STEP of the puppy product.
Default compatible cup rim thickness: 2.5–5.0 mm; flexible silicone/TPU pads compensate for differences in cup wall curvature and thickness.
Maximum intrusion into the cup: 12 mm (default design limit), preserving most of the cup opening for drinking.
Prototype outer envelope target: width 54 × depth 67 mm; approximately 52 mm above the cup rim and approximately 13 mm below.
Mouth jet: approximately 25° downward relative to horizontal, aimed at the liquid surface near the center of an 80 mm cup opening.
Hard shell prototype: PETG or ABS/ASA, recommended wall thickness 2.0–2.4 mm; paw pads: TPU 85A–95A. For mass production, flame-retardant PC+ABS housing and detachable, washable silicone paw pads are recommended.

Functional Architecture

A Delta BSB0205HP-00EFG four-wire PWM micro centrifugal fan is placed in the head; the body is nominally 20×20×5.28 mm, maximum envelope 20.2×20.2×5.38 mm, with dual-side air intake at the back of the head and a flat nozzle air outlet at the mouth.
A single-cell protected 400 mAh thin lithium polymer battery pack (Adafruit 3898 / PKCELL LIPO 801735, approximately 36×17×7.8 mm) is arranged in the body according to the original battery center and angle of Build186, with the control board located below the back button.
USB-C is for 5 V power input only; default charging current does not exceed 0.4 A, in accordance with the datasheet upper limit of the selected 400 mAh battery pack.
A custom PCB is used to fit the existing 36×16 mm board outline and the fixed button, battery, and USB interface; the existing space is not replaced with a development board. The control function is a single-button switch for the full-speed fan, retaining charging, battery temperature, undervoltage, and fault shutdown behavior; the fan stops when USB is connected and does not automatically resume when the cable is unplugged.

Full-Speed Single-Setting Control and Redesign Boundaries

The only operating setting is full speed 100%, selected by the user. The button continues to use the default interaction of long-press 1.5 seconds to power on/off; low/medium/high switching is removed, and no new housing openings or indicator lights are added. The existing appearance of the restored puppy, the cup-hanging relationship, the 36×16 mm board edge notch, the 1.6 mm board thickness, and the fixed interface positions are retained; the latest STEP is not exported.

The Delta BSB0205HP-00EFG original specification (project has stored PDF physical page 9, document page 7) clearly states: both 100% duty cycle and PWM wire disconnected are maximum speed, and the PWM input has an internal pull-up. Therefore, the full-speed solution leaves the blue PWM wire independently insulated and unconnected, removing the Q1/R11/R12 external speed-control output chain; do not connect the PWM input directly to 5V. Shutdown is achieved by cutting power to the fan; disconnecting the blue wire cannot be regarded as power-off. Physical page 10 explains the power supply and external PWM timing sequence; not connecting external PWM avoids applying control voltage in reverse from the main controller.

The full-speed circuit retains the STM32C011F4U6TR to handle long-press single-button operation, FG speed feedback, battery sampling, and fault restart determination; PA6 is not connected and does not generate PWM. Independent undervoltage/USB/fault shutdown and hardware latch are retained, as well as charging temperature control; removing the MCU would require building an equivalent function separately, and this replacement is not currently being made. The exact materials to remove are Q1, R11, R12; the uses of Q2/Q3 are retained. Copper layer count, connectivity, current carrying, thermal, and assembly fit must be verified by subsequent layout and actual testing.

Safety and Cleaning

The product's center of gravity remains outside the cup wall; the two paws share the load separately, and high-friction flexible pads are used to reduce vibration slippage.
The air intake is provided with a finger guard grille; the mouth channel is provided with bends and grilles that make the fan impeller unreachable.
The charging port faces downward and away from the cup opening; do not mount the product on a cup containing a drink while charging.
This round of design arranges seams and drainage paths according to the concept of daily splash protection, and does not claim water immersion or machine washability.