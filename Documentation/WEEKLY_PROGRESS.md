# Capstone Project Weekly Progress

This document provides a weekly record of the progress made throughout the development of the Rover with Robotic Arm and Thermal Detection project. Each section summarizes the major tasks, accomplishments, and milestones completed during that week.

---

## Week 1 - Project Planning and Research

### Accomplishments

- Developed the initial concept for a remotely controlled rover equipped with a robotic arm, thermal detection, object detection, and a user interface.
- Researched how the different hardware and software components of the rover could communicate and operate together as a complete system.
- Researched potential components and materials required to construct the rover.
- Compared different hardware options based on cost, performance, compatibility, and effectiveness to keep the project within a reasonable budget while still meeting its requirements.
- Determined the general system architecture and responsibilities of the major components.
- Created the project's initial `README.md` file.
- Documented the major components, project goals, planned functionality, and development tasks required to complete the rover.
- Created a functional diagram showing how the major components of the rover system will interact.

### Week 1 Outcome

By the end of Week 1, the overall project concept and system design had been established. The required hardware and software components were identified, and an initial development plan was created to guide the construction and implementation of the rover.

---

## Week 2 - Component Acquisition and Initial Assembly

### Accomplishments

- Purchased the initial materials and components required to begin constructing the rover.
- Continued improving and reorganizing the project's `README.md` documentation.
- Corrected formatting and image display issues within the GitHub documentation.
- Began physical assembly of the robotic arm.
- Completed the initial assembly of the robotic arm and inspected the system for proper installation of its components.
- Powered and booted the robotic arm to verify that the controller and servos initialized correctly.
- Verified that the robotic arm successfully moved to its pre-programmed zero position during startup.
- Confirmed that the initial robotic arm hardware was functioning properly before beginning software integration and custom control development.

### Week 2 Outcome

By the end of Week 2, the project had progressed from the planning stage into initial hardware implementation. The robotic arm was assembled and successfully tested through its startup procedure, while the project documentation was further organized and improved.

---

## Week 3 - Robotic Arm Testing and Verification

### Accomplishments
- Installed and configured the Hiwonder LeArm PC control software and required serial driver.
- Connected the robotic arm to the computer and verified successful communication through the PC software.
- Checked the arm's calibration and confirmed that the servos returned to their expected neutral positions.
- Made a small adjustment to the gripper calibration so that the jaws properly align when closed.
- Tested individual servo movement using Slider Control Mode and confirmed that all six joints and the gripper operate correctly.
- Tested Coordinate Control Mode and verified that the arm can move the end effector using X, Y, and Z commands.
- Investigated the provided factory action-group files and determined that the downloaded files were designed for the BUS-servo version of the arm rather than the PWM-servo version being used.
- Avoided using the incompatible BUS-servo action files after confirming that they caused incorrect arm movement.
- Tested the included wireless controller and verified that the arm is capable of receiving remote-control commands through the controller and receiver.
- Confirmed that the provided Arduino software supports PWM servo control, which will be useful when custom arm control is implemented later.

### Week 3 Outcome

The robotic arm was successfully connected, calibrated, and tested through both the PC software and the included wireless controller. Individual joint control and coordinate-based movement were verified, confirming that the arm hardware and controller are functioning properly. Compatibility differences between the PWM and BUS-servo versions were also identified, which will help ensure that the correct software and commands are used when Raspberry Pi and PS5 controller integration begins.

---

## Week 4 - Raspberry Pi Camera and Controller Integration

### Accomplishments

- Connected the RGB USB camera to the Raspberry Pi 5 and verified that it was successfully recognized by the system.

- Tested the RGB camera by capturing images and displaying a live video feed.

- Verified that the RGB camera's night vision mode functions correctly in low-light conditions.

- Connected the MLX90640 thermal camera directly to the Raspberry Pi 5 through the GPIO pins using I2C communication.

- Enabled I2C communication on the Raspberry Pi and confirmed that the MLX90640 was detected at its expected address of `0x33`.

- Installed the required Python libraries for communicating with and processing data from the MLX90640 thermal camera.

- Created and tested a Python program that reads the MLX90640's 32 x 24 thermal sensor array and displays the minimum, maximum, and average detected temperatures.

- Created an OpenCV-based thermal camera program that converts the MLX90640 temperature data into a live thermal image.

- Connected the PS5 DualSense controller to the Raspberry Pi 5 through Bluetooth.

- Successfully paired, bonded, trusted, and connected the DualSense controller to the Raspberry Pi, establishing the communication path needed for future rover and robotic arm control.

### Week 4 Outcome

By the end of Week 4, the Raspberry Pi 5 was successfully connected to the RGB camera, MLX90640 thermal camera, and PS5 DualSense controller. The RGB camera was verified to provide both standard and night vision video, while the thermal camera successfully produced temperature readings and a live colorized thermal image. The PS5 controller was also successfully connected through Bluetooth, completing the initial setup of the main camera and controller devices that will later be integrated into the rover control system.

---

## Week 5 - RGB Camera UI Integration and Rover Frame Development

### Accomplishments

- Configured the Raspberry Pi 5 to run the RGB camera video stream through a Flask server.

- Connected the RGB camera feed from the Raspberry Pi to the laptop over the local network using the Pi's IP address.

- Integrated the RGB camera stream into the rover's existing frontend and backend UI system.

- Verified that the live RGB camera feed could be viewed directly inside the camera display area of the rover UI.

- Integrated the existing YOLOv8 object detection system with the Raspberry Pi camera stream.

- Configured the Raspberry Pi to run the object detection code so detected objects and bounding boxes could be processed before the video feed was sent to the laptop UI.

- Set up the project repository on the Raspberry Pi using GitHub so the rover software can be updated more easily as development continues.

- Installed and configured the required Python packages, including Flask, OpenCV, NumPy, and Ultralytics, inside the Raspberry Pi virtual environment.

- Verified communication between the Raspberry Pi and laptop using the Flask video stream endpoint and local network connection.

- Began development of the rover's physical body and frame for 3D printing.

- Started planning the size, layout, and placement of major rover components including the Raspberry Pi, cameras, motors, electronics, and other hardware.

- Began considering how the frame will provide enough strength and mounting space while still being practical to manufacture using a 3D printer.

### Week 5 Outcome

By the end of Week 5, the RGB camera system was successfully moved from a standalone Raspberry Pi camera test into the rover's main UI system. The Raspberry Pi now captures the RGB camera feed, runs YOLOv8 object detection, and streams the processed video over the local network so it can be viewed directly inside the laptop UI. The GitHub repository was also set up on the Raspberry Pi to simplify future software updates and development. In addition to the software integration, initial development of the rover's physical body and frame began, with focus placed on designing a 3D-printable structure that will support and organize the rover's main hardware components.

---

## Week 6 - Thermal Camera UI Integration and Motor Driver Testing

### Accomplishments

- Successfully connected the MLX90640 thermal camera feed to the rover's user interface.

- Implemented WebSocket communication between the Raspberry Pi and laptop UI to transmit the thermal camera data in real time.

- Verified that the thermal camera feed could be viewed directly inside the rover UI while the MLX90640 remained connected to the Raspberry Pi through I2C.

- Confirmed that the Raspberry Pi could continuously read the MLX90640's 32 x 24 thermal sensor data and send the processed thermal image to the frontend.

- Integrated the thermal camera into the existing rover software system alongside the RGB camera functionality.

- Connected the rover motors to their motor drivers and verified the required power and control connections.

- Created a basic motor test program to verify the core functionality of the motors and motor drivers.

- Used the test program to confirm that the Raspberry Pi/rover control system could send commands to the motor drivers and operate the connected motors.

- Began testing the motor system separately from the full rover control software so that basic hardware functionality could be confirmed before integrating movement controls into the main system.

### Week 6 Outcome

By the end of Week 6, the MLX90640 thermal camera was successfully integrated into the rover's user interface using WebSocket communication. The Raspberry Pi is now able to collect thermal data through I2C, process it into a usable thermal image, and transmit the feed to the laptop UI in real time. This completes another major part of the rover's camera system and allows both RGB and thermal imaging to be incorporated into the overall rover interface.

The rover's drive system also began hardware testing this week. The motors were connected to their motor drivers, and a test program was created to verify the basic operation of the motors and drivers. Confirming this core functionality provides the foundation for the next stage of development, which will involve integrating motor control with the rover's main control system and controller inputs.

---

## Week 8 - PS5 Controller Integration and Proportional Rover Drive

### Accomplishments

- Reconnected and successfully paired the PS5 DualSense controller with the Raspberry Pi 5 through Bluetooth.

- Verified that the Raspberry Pi could recognize the DualSense controller and establish the connection required for future rover and robotic arm controls.

- Connected the Arduino directly to the Raspberry Pi through USB, allowing the same connection to provide both power to the Arduino and serial communication between the two devices.

- Established the control architecture where the Raspberry Pi reads commands from the PS5 controller and sends motor control information to the Arduino over USB serial communication.

- Confirmed the rover motor layout so that Motors 1 and 2 control the right side of the rover while Motors 3 and 4 control the left side.

- Updated the Arduino motor control program to accept independent left-side and right-side motor speed commands from the Raspberry Pi.

- Changed the motor control system from simple forward, backward, left, right, and stop commands to signed speed values ranging from \`-255\` to \`255\`.

- Added proportional motor speed control so that the amount the PS5 controller joystick is moved determines the speed of the rover motors.

- Implemented differential drive mixing so that forward/backward movement and steering can be controlled simultaneously using the left analog stick.

- Added zero-radius turning functionality by allowing the left and right motor groups to rotate in opposite directions when the joystick is moved fully left or right.

- Added a joystick dead zone to prevent small analog stick movements or controller drift from unintentionally moving the rover.

- Added a communication safety timeout to the Arduino so that the motors automatically stop if commands from the Raspberry Pi are interrupted or lost.

- Updated the Raspberry Pi controller_drive.py program to read the DualSense analog stick values, calculate proportional left and right motor speeds, and continuously transmit those values to the Arduino.

### Week 8 Outcome

By the end of Week 8, the PS5 DualSense controller, Raspberry Pi, Arduino, and rover motor control system were integrated into a single control architecture. The Raspberry Pi can now interpret analog joystick input and convert it into proportional left and right motor speed commands that are sent to the Arduino through USB serial communication. The updated system supports proportional forward and backward movement, gradual steering, and zero-radius turning while also incorporating a communication safety timeout. This establishes the primary manual driving control system that will be used once the rover wheels and drivetrain are fully mounted.

---

---

## Week 9 - Power Distribution Planning and Motor Encoder Research

### Accomplishments

- Researched methods for efficiently and safely distributing power throughout the rover's electrical system.

- Reviewed the power requirements of the Raspberry Pi 5, Arduino, robotic arm, and motor drivers to determine how each component would receive the appropriate voltage and current.

- Developed a power distribution plan using the rover's 12V 20Ah LiFePO4 battery as the primary power source for the system.

- Planned the use of DC-DC buck converters to step down the battery voltage to 5V for the Raspberry Pi and 7.5V for the robotic arm while supplying 12V directly to the motor drivers.

- Researched fused power distribution blocks to organize electrical connections and provide individual circuit protection for the different components.

- Investigated appropriate fuse ratings, wire sizes, and connection methods to ensure reliable power delivery and reduce the risk of electrical faults.

- Ordered the necessary power distribution components and wiring accessories to begin assembling the rover's electrical power system.

- Began researching the integrated motor encoders and how they can be used to monitor the rotational speed of each of the rover's four motors.

- Investigated how encoder pulse signals can be processed by the Arduino to calculate individual motor speeds in revolutions per minute (RPM).

- Reviewed the specifications of the 110 RPM motors and their encoders to determine the information needed for accurate RPM calculations.

- Researched how the calculated motor RPM values can be combined with the 65 mm wheel diameter to determine the linear speed of each wheel and estimate the rover's overall travel speed.

- Began planning how encoder measurements and calculated speed values will eventually be transmitted from the Arduino through the Raspberry Pi to the user interface for real-time monitoring.

- Began planning how the 4 encoders will be mapped to the Arduino which includes mapping the channel pins as well as power and ground. Plan to use simple distribution block using breadboad so that all 4 power and grounds can be mapped to geter to a single 5V and GND pin on the Arduino 

### Week 9 Outcome

By the end of Week 9, significant progress was made toward finalizing the rover's electrical power system and planning its motor speed monitoring functionality. A power distribution architecture was developed to supply the Raspberry Pi, Arduino, robotic arm, and motor drivers from the primary 12V battery while using voltage regulators and fused circuits to provide appropriate power and protection. The necessary components were ordered in preparation for electrical integration. Additionally, initial research was conducted on utilizing the motor encoders to measure individual wheel RPM and calculate the rover's travel speed using the wheel diameter. This research establishes the foundation for implementing real-time motor feedback and displaying wheel speed information in the rover's user interface during future development.

---

## Week 10 - Power Distribution Assembly and Motor Encoder Integration

### Accomplishments

- Began assembling the rover's electrical power distribution system using the components and wiring materials researched and ordered during Week 9.

- Soldered the necessary wire connections to create more secure and reliable electrical connections throughout the rover's power system.

- Installed and wired the six-circuit fused power distribution block to distribute power from the primary 12V 20Ah LiFePO4 battery to the rover's electrical components.

- Connected the power distribution system to the motor drivers and DC-DC buck converters responsible for supplying the appropriate voltages to the Raspberry Pi and robotic arm.

- Added individual fuses to the power distribution block to protect the connected components and wiring from excessive current and potential short circuits.

- Organized the power connections to provide a centralized power source for the rover while reducing the number of separate connections required at the battery.

- Continued integrating the motor encoders into the rover's control system to provide feedback on the rotational speed of each wheel.

- Wired the encoders for all four motors to the Arduino using a breadboard to organize the connections and distribute shared power and ground connections.

- Used the breadboard's power rails to connect the encoder power and ground wires together, allowing the encoders to share the appropriate Arduino power and ground pins while maintaining separate signal connections for each motor.

- Updated the Arduino `motors.ino` program to incorporate encoder pulse counting and calculate the rotational speed of each motor in revolutions per minute (RPM).

- Added calculations to convert the measured wheel RPM values into estimated linear speeds using the rover's wheel diameter.

- Implemented serial telemetry output so that the Arduino can report the individual motor RPM and calculated speed measurements to the console.

- Updated the Raspberry Pi `controller_drive.py` program to receive and process the encoder telemetry transmitted by the Arduino through USB serial communication.

- Added functionality to print the encoder RPM and speed measurements in the Raspberry Pi's Python environment, allowing motor feedback to be monitored alongside the existing PS5 controller input and motor control system.

- Maintained the existing proportional driving and differential steering functionality while expanding the communication between the Raspberry Pi and Arduino to support motor telemetry.

- Prepared the updated power distribution and encoder feedback systems for testing to verify proper electrical connections, encoder readings, RPM calculations, and serial communication.

### Week 10 Outcome

By the end of Week 10, significant progress was made in assembling the rover's electrical power system and integrating motor encoder feedback into the existing control architecture. The power distribution system was assembled using a fused distribution block, soldered wiring connections, and individual circuit fuses to provide organized power delivery and electrical protection for the rover's components. Additionally, all four motor encoders were wired to the Arduino using a breadboard to share power and ground connections while maintaining independent encoder signals. The Arduino `motors.ino` program was updated to calculate individual wheel RPM and estimated linear speed from encoder measurements, while the Raspberry Pi `controller_drive.py` program was modified to receive and display this telemetry in the Python console. These changes establish the hardware connections and software foundation needed for real-time motor speed monitoring. However, the complete system still requires testing and verification to confirm that the encoder readings, speed calculations, power distribution connections, and communication between the Arduino and Raspberry Pi function correctly.

---

## Week 11 - PS5 Controller and Robotic Arm Integration

### Accomplishments

- Began integrating the robotic arm into the rover's existing Raspberry Pi control system so that the arm can eventually be controlled using the same PS5 DualSense controller used to drive the rover.

- Connected the LeArm ESP32 controller directly to the Raspberry Pi through USB and verified that the connection was detected successfully as `/dev/ttyUSB0`.

- Confirmed that the LeArm controller uses a CH341 USB-to-serial interface and identified its persistent serial device path for use in the Python control program.

- Reconnected the PS5 DualSense controller to the Raspberry Pi through Bluetooth and verified that Linux successfully detected the controller and registered the required input devices.

- Identified `/dev/input/js0` as the primary DualSense controller input and confirmed that the additional `/dev/input/js1` device corresponds to the controller's motion sensors.

- Created a Python controller input test using Pygame to verify that the Raspberry Pi could continuously read joystick, trigger, D-pad, and button inputs from the DualSense controller.

- Determined the Pygame axis and button mappings for the DualSense controller, including the left and right analog sticks, L1/R1, L2/R2, face buttons, and D-pad.

- Kept the left analog stick reserved for the existing rover motor control system so that robotic arm inputs do not interfere with the rover's proportional driving and differential steering controls.

- Created an initial serial communication test between the Raspberry Pi and the LeArm ESP32 using Python and PySerial.

- Successfully sent PWM servo commands from the Raspberry Pi to the LeArm controller through USB serial communication at 9600 baud.

- Verified Raspberry Pi control of the robotic arm by commanding the gripper servo to open and close through a Python test program.

- Developed a new `controller_arm.py` program that reads live PS5 controller input and converts the selected controls into PWM servo commands for the robotic arm.

- Tested live gripper control using the DualSense controller and confirmed that the complete control path from the PS5 controller through the Raspberry Pi and ESP32 to the robotic arm functions correctly.

- Added right-stick horizontal control for Servo ID6 to rotate the robotic arm's base left and right.

- Added right-stick vertical control for Servo ID5 to move the shoulder joint up and down.

- Corrected the shoulder control direction after testing showed that the initial joystick Y-axis mapping was inverted.

- Added L1 and R1 button control for Servo ID4 to move the elbow joint in both directions.

- Expanded the safe PWM range for the elbow after testing showed that the initial minimum value of 1200 did not provide enough downward range of motion.

- Added Square and X button control for Servo ID3 to adjust the wrist pitch.

- Added Circle and Triangle button control for Servo ID2 to rotate the wrist.

- Added L2 and R2 trigger control for Servo ID1 to open and close the gripper.

- Implemented software limits for each servo to reduce the possibility of accidentally commanding the arm beyond its intended mechanical range during testing.

- Added incremental servo movement so that holding a controller input moves the selected joint smoothly instead of immediately commanding the servo to a distant position.

- Successfully verified direct PS5 controller control of all six robotic arm servos through the Raspberry Pi and LeArm ESP32 controller.

### Week 11 Outcome

By the end of Week 11, the PS5 DualSense controller was successfully integrated with the robotic arm through the Raspberry Pi. The Raspberry Pi was able to communicate directly with the LeArm ESP32 through USB serial communication while simultaneously receiving controller inputs through Bluetooth. A new `controller_arm.py` program was developed to translate DualSense inputs into PWM commands for each of the arm's six servos. The right analog stick now controls the arm's base and shoulder, L1/R1 control the elbow, Square/X control wrist pitch, Circle/Triangle control wrist rotation, and L2/R2 control the gripper. The left analog stick remains reserved for rover driving so the existing motor controls are not affected. Individual servo directions and movement ranges were tested and adjusted as needed, including correcting the inverted shoulder direction and increasing the elbow's available range of motion. The next step will be to merge the working robotic arm control functionality into the existing `controller_drive.py` program so that a single PS5 controller can operate both the rover's drive system and robotic arm at the same time.

---

## Week 12 - Robotic Arm Control Refinement and Rover Hardware Integration

### Accomplishments

- Continued improving the Raspberry Pi `controller_arm.py` program used to control the robotic arm with the PS5 DualSense controller.

- Expanded the available PWM movement ranges for the robotic arm joints after testing showed that the earlier software limits were too restrictive and prevented some joints from using their full available range of motion.

- Verified through additional testing that the arm can safely operate throughout the selected movement range without placing noticeable strain on the servos, allowing the broader PWM range to remain in use.

- Identified an issue where a joint could suddenly move toward the default 1500 PWM position when it was first controlled after starting the program.

- Determined that the sudden movement occurred because the Python program initially assumed that all servos were positioned at 1500 instead of knowing the actual position where each joint had previously been left.

- Investigated the LeArm ESP32 servo position read command as a possible method of retrieving the current joint positions directly from the arm controller.

- Determined that the factory firmware currently installed on the LeArm ESP32 does not return the complete servo position information provided by newer versions of the Hiwonder firmware.

- Developed an alternative position-tracking system using an `arm_positions.json` file to store the most recently commanded position of each of the six robotic arm servos.

- Updated `controller_arm.py` so that the program automatically saves the current position of each joint while the arm is being controlled.

- Added functionality to load the previously saved servo positions whenever the program starts, allowing each joint to continue moving smoothly from its last commanded position instead of immediately jumping toward a default position.

- Successfully tested the updated position-tracking system and confirmed that the robotic arm now resumes control smoothly from its previous position.

- Maintained the completed PS5 controller mapping for all six robotic arm servos while keeping the left analog stick available for the rover's existing drive controls.

- Confirmed that the robotic arm and rover drive programs can remain as separate Python files during development, allowing the arm and drivetrain to be tested independently while still using the same PS5 controller.

- Finalized a physical mounting plan for the robotic arm and camera system on the rover, including the planned placement and general appearance of the arm and camera mounts on the completed chassis.

- Completed the rover's core powertrain assembly, establishing the main drivetrain and electrical structure required for the rover to operate as a complete mobile platform.

- Completed the core electrical connections throughout the rover and soldered the primary connections to provide more secure and stable electrical contact compared with temporary wiring connections.

- Continued organizing the rover's power and control wiring so that the Raspberry Pi, motor drivers, robotic arm, sensors, and other major components can be integrated into the final chassis configuration.

### Week 12 Outcome

By the end of Week 12, the robotic arm control system was further refined and the rover's main hardware integration progressed significantly. The arm's software movement limits were expanded to provide a larger usable range of motion, and testing confirmed that the selected range could be used without placing noticeable strain on the servos. A major control issue was also resolved by replacing the fixed 1500 PWM startup assumption with a JSON-based position-tracking system. The updated `controller_arm.py` program now saves the last commanded position of every joint and reloads those values when the program starts, preventing the arm from unexpectedly snapping toward a default position when a new joint is selected.

In addition to the software improvements, the physical design of the rover continued to move toward its final configuration. A mounting plan was finalized for the robotic arm and camera system, establishing how these components will be positioned on the rover chassis. The core powertrain was also completed, and the rover's main electrical connections were soldered to improve reliability and provide more stable connections throughout the system. These improvements bring both the hardware and software closer to the final integrated rover, with the next stage focused on operating the drivetrain and robotic arm together and completing the final mounting and system integration.

---

## Weeks 13 and 14 - Final Powertrain Assembly and Physical Hardware Integration

### Accomplishments

- Finalized soldering the remaining electrical connections throughout the rover's powertrain to provide secure and stable connections between the major electrical components.

- Completed the permanent wiring connections for the rover's power distribution system, motor drivers, voltage converters, and other electrical components.

- Secured the electrical components to the rover's frame to prevent unwanted movement during operation and establish a more permanent hardware configuration.

- Continued organizing the power and control wiring throughout the chassis to reduce unnecessary clutter and minimize interference with the rover's moving components.

- Implemented the physical mounting plan developed during Week 12 for the robotic arm and camera system.

- Installed mounting brackets for both the RGB and MLX90640 thermal cameras, providing dedicated mounting locations for each camera on the rover.

- Positioned the camera mounting brackets to provide the cameras with a forward-facing view of the rover's operating environment.

- Installed an additional mounting bracket above the rover's chassis to provide an elevated platform for the robotic arm.

- Established a dedicated mounting location for the robotic arm while maintaining space underneath for the rover's electrical components and wiring.

- Continued integrating the mechanical and electrical systems into a single mobile platform rather than maintaining the individual components as separate development setups.

- Brought the rover closer to its final physical configuration in preparation for complete system testing and the final project demonstration.

### Weeks 13 and 14 Outcome

By the end of Weeks 13 and 14, the primary focus was on completing the physical assembly of the rover and implementing the mounting plan developed during Week 12. The remaining electrical connections throughout the powertrain were soldered to improve connection reliability and reduce the likelihood of wires becoming disconnected during operation. The electrical components were also secured to the rover's frame, providing a more organized and permanent hardware configuration.

The mechanical assembly progressed with the installation of mounting brackets for both the RGB and thermal cameras. An additional elevated mounting bracket was installed above the chassis to provide a dedicated platform for the robotic arm while maintaining sufficient space for the electrical components underneath.

These accomplishments bring the rover significantly closer to its final design by combining the drivetrain, power distribution system, camera system, and robotic arm mounting structure into a single physical platform. The remaining focus is on final system testing, verifying that the hardware and software operate together as intended, and preparing the rover for its final project demonstration.

---