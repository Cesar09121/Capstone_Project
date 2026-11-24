import pygame
import serial
import time
import json
import os

# ============================================================
# CONNECTION SETTINGS
# ============================================================

ARM_PORT = "/dev/serial/by-id/usb-1a86_USB_Serial-if00-port0"
BAUD_RATE = 9600

DEADZONE = 0.20

CMD_SERVO_MOVE = 0x03

POSITION_FILE = "arm_positions.json"


# ============================================================
# SERVO LIMITS
#
# These are intentionally broad for testing.
# We will narrow them after finding each joint's real
# mechanical limits.
# ============================================================

# ID1 - Gripper
GRIPPER_MIN = 500
GRIPPER_MAX = 1500
GRIPPER_STEP = 5

# ID2 - Wrist Rotation
WRIST_ROTATE_MIN = 500
WRIST_ROTATE_MAX = 2500
WRIST_ROTATE_STEP = 5

# ID3 - Wrist Pitch
WRIST_PITCH_MIN = 500
WRIST_PITCH_MAX = 2500
WRIST_PITCH_STEP = 5

# ID4 - Elbow
ELBOW_MIN = 500
ELBOW_MAX = 2500
ELBOW_STEP = 5

# ID5 - Shoulder
SHOULDER_MIN = 500
SHOULDER_MAX = 2500
SHOULDER_STEP = 5

# ID6 - Base Rotation
BASE_MIN = 500
BASE_MAX = 2500
BASE_STEP = 5


# ============================================================
# DUALSENSE BUTTON MAPPING
# ============================================================

CROSS_BUTTON = 0
CIRCLE_BUTTON = 1
TRIANGLE_BUTTON = 2
SQUARE_BUTTON = 3

L1_BUTTON = 4
R1_BUTTON = 5

L2_BUTTON = 6
R2_BUTTON = 7


# ============================================================
# POSITION STORAGE
# ============================================================

DEFAULT_POSITIONS = {
    "1": 1500,
    "2": 1500,
    "3": 1500,
    "4": 1500,
    "5": 1500,
    "6": 1500
}


def load_positions():
    """
    Load the last commanded servo positions.

    If no saved file exists yet, start at 1500.
    """

    if not os.path.exists(POSITION_FILE):
        print("No saved arm position file found.")
        print("Starting with default positions.")
        return DEFAULT_POSITIONS.copy()

    try:
        with open(POSITION_FILE, "r") as file:
            positions = json.load(file)

        # Make sure all six IDs exist
        for servo_id in DEFAULT_POSITIONS:
            if servo_id not in positions:
                positions[servo_id] = DEFAULT_POSITIONS[servo_id]

        return positions

    except Exception as error:
        print(f"Could not load saved positions: {error}")
        print("Using default positions instead.")
        return DEFAULT_POSITIONS.copy()


def save_positions(positions):
    """
    Save the current commanded positions.
    """

    try:
        with open(POSITION_FILE, "w") as file:
            json.dump(
                positions,
                file,
                indent=4
            )

    except Exception as error:
        print(f"\nCould not save arm positions: {error}")


# ============================================================
# SERVO COMMAND
# ============================================================

def move_servo(ser, servo_id, pulse, duration=80):
    """
    Move one PWM servo.
    """

    pulse = int(pulse)

    pulse = max(
        500,
        min(2500, pulse)
    )

    # ID1 gripper limit
    if servo_id == 1:
        pulse = min(pulse, 1500)

    time_low = duration & 0xFF
    time_high = (duration >> 8) & 0xFF

    pulse_low = pulse & 0xFF
    pulse_high = (pulse >> 8) & 0xFF

    packet = bytes([
        0x55,
        0x55,
        0x08,
        CMD_SERVO_MOVE,
        0x01,
        time_low,
        time_high,
        servo_id,
        pulse_low,
        pulse_high
    ])

    ser.write(packet)
    ser.flush()


# ============================================================
# INITIALIZE CONTROLLER
# ============================================================

pygame.init()
pygame.joystick.init()

if pygame.joystick.get_count() == 0:
    print("No controller detected.")
    raise SystemExit

controller = pygame.joystick.Joystick(0)
controller.init()


# ============================================================
# CONNECT TO ARM
# ============================================================

arm = serial.Serial(
    ARM_PORT,
    BAUD_RATE,
    timeout=0.1
)

time.sleep(2)


# ============================================================
# LOAD LAST POSITIONS
# ============================================================

positions = load_positions()

gripper_position = int(positions["1"])
wrist_rotate_position = int(positions["2"])
wrist_pitch_position = int(positions["3"])
elbow_position = int(positions["4"])
shoulder_position = int(positions["5"])
base_position = int(positions["6"])


print()
print("Loaded arm positions:")
print(f"ID1 Gripper:       {gripper_position}")
print(f"ID2 Wrist Rotate:  {wrist_rotate_position}")
print(f"ID3 Wrist Pitch:   {wrist_pitch_position}")
print(f"ID4 Elbow:         {elbow_position}")
print(f"ID5 Shoulder:      {shoulder_position}")
print(f"ID6 Base:          {base_position}")

print()
print(f"Controller: {controller.get_name()}")
print("Arm connected.")
print()
print("RIGHT STICK X      = Base rotation")
print("RIGHT STICK Y      = Shoulder")
print("L1 / R1            = Elbow")
print("SQUARE / X         = Wrist pitch")
print("CIRCLE / TRIANGLE  = Wrist rotation")
print("L2 / R2            = Gripper")
print("LEFT STICK         = Rover only / untouched")
print()
print("Ctrl+C to stop")
print()


# ============================================================
# MAIN LOOP
# ============================================================

try:
    while True:

        pygame.event.pump()

        # ----------------------------------------------------
        # Controller inputs
        # ----------------------------------------------------

        right_x = controller.get_axis(3)
        right_y = controller.get_axis(4)

        l1_pressed = controller.get_button(L1_BUTTON)
        r1_pressed = controller.get_button(R1_BUTTON)

        square_pressed = controller.get_button(SQUARE_BUTTON)
        cross_pressed = controller.get_button(CROSS_BUTTON)

        circle_pressed = controller.get_button(CIRCLE_BUTTON)
        triangle_pressed = controller.get_button(TRIANGLE_BUTTON)

        l2_pressed = controller.get_button(L2_BUTTON)
        r2_pressed = controller.get_button(R2_BUTTON)

        # ----------------------------------------------------
        # Save previous values
        # ----------------------------------------------------

        old_base = base_position
        old_shoulder = shoulder_position
        old_elbow = elbow_position
        old_wrist_pitch = wrist_pitch_position
        old_wrist_rotate = wrist_rotate_position
        old_gripper = gripper_position

        # ====================================================
        # ID6 - BASE
        # ====================================================

        if right_x > DEADZONE:
            base_position += BASE_STEP

        elif right_x < -DEADZONE:
            base_position -= BASE_STEP

        base_position = max(
            BASE_MIN,
            min(BASE_MAX, base_position)
        )

        # ====================================================
        # ID5 - SHOULDER
        # ====================================================

        if right_y < -DEADZONE:
            shoulder_position += SHOULDER_STEP

        elif right_y > DEADZONE:
            shoulder_position -= SHOULDER_STEP

        shoulder_position = max(
            SHOULDER_MIN,
            min(SHOULDER_MAX, shoulder_position)
        )

        # ====================================================
        # ID4 - ELBOW
        # ====================================================

        if l1_pressed:
            elbow_position -= ELBOW_STEP

        elif r1_pressed:
            elbow_position += ELBOW_STEP

        elbow_position = max(
            ELBOW_MIN,
            min(ELBOW_MAX, elbow_position)
        )

        # ====================================================
        # ID3 - WRIST PITCH
        # ====================================================

        if square_pressed:
            wrist_pitch_position += WRIST_PITCH_STEP

        elif cross_pressed:
            wrist_pitch_position -= WRIST_PITCH_STEP

        wrist_pitch_position = max(
            WRIST_PITCH_MIN,
            min(
                WRIST_PITCH_MAX,
                wrist_pitch_position
            )
        )

        # ====================================================
        # ID2 - WRIST ROTATION
        # ====================================================

        if circle_pressed:
            wrist_rotate_position -= WRIST_ROTATE_STEP

        elif triangle_pressed:
            wrist_rotate_position += WRIST_ROTATE_STEP

        wrist_rotate_position = max(
            WRIST_ROTATE_MIN,
            min(
                WRIST_ROTATE_MAX,
                wrist_rotate_position
            )
        )

        # ====================================================
        # ID1 - GRIPPER
        # ====================================================

        if l2_pressed:
            gripper_position -= GRIPPER_STEP

        elif r2_pressed:
            gripper_position += GRIPPER_STEP

        gripper_position = max(
            GRIPPER_MIN,
            min(GRIPPER_MAX, gripper_position)
        )

        # ====================================================
        # SEND COMMANDS
        # ====================================================

        moved = False

        if base_position != old_base:
            move_servo(
                arm,
                6,
                base_position,
                80
            )
            moved = True

        if shoulder_position != old_shoulder:
            move_servo(
                arm,
                5,
                shoulder_position,
                80
            )
            moved = True

        if elbow_position != old_elbow:
            move_servo(
                arm,
                4,
                elbow_position,
                80
            )
            moved = True

        if wrist_pitch_position != old_wrist_pitch:
            move_servo(
                arm,
                3,
                wrist_pitch_position,
                80
            )
            moved = True

        if wrist_rotate_position != old_wrist_rotate:
            move_servo(
                arm,
                2,
                wrist_rotate_position,
                80
            )
            moved = True

        if gripper_position != old_gripper:
            move_servo(
                arm,
                1,
                gripper_position,
                80
            )
            moved = True

        # ====================================================
        # SAVE CURRENT POSITIONS
        # ====================================================

        if moved:

            positions = {
                "1": gripper_position,
                "2": wrist_rotate_position,
                "3": wrist_pitch_position,
                "4": elbow_position,
                "5": shoulder_position,
                "6": base_position
            }

            save_positions(positions)

            print(
                f"ID1:{gripper_position} | "
                f"ID2:{wrist_rotate_position} | "
                f"ID3:{wrist_pitch_position} | "
                f"ID4:{elbow_position} | "
                f"ID5:{shoulder_position} | "
                f"ID6:{base_position}",
                end="\r"
            )

        time.sleep(0.03)


except KeyboardInterrupt:

    print()
    print("Stopping arm controller...")


finally:

    # Save once more before closing
    final_positions = {
        "1": gripper_position,
        "2": wrist_rotate_position,
        "3": wrist_pitch_position,
        "4": elbow_position,
        "5": shoulder_position,
        "6": base_position
    }

    save_positions(final_positions)

    arm.close()
    pygame.quit()