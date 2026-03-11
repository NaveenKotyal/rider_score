import math

def detect_events(data):

    events = []

    accx = data["Acc_X"]
    accy = data["Acc_Y"]
    accz = data["Acc_Z"]

    gx = data["Gyro_X"]
    gy = data["Gyro_Y"]
    gz = data["Gyro_Z"]

    # acceleration magnitude
    acc_mag = math.sqrt(accx**2 + accy**2 + accz**2)

    # gyro magnitude
    gyro_mag = math.sqrt(gx**2 + gy**2 + gz**2)

    # Crash
    if acc_mag > 6 and gyro_mag > 5:
        events.append("crash")

    # Harsh acceleration
    if accx > 2:
        events.append("harsh_accel")

    # Harsh braking
    if accx < -2:
        events.append("harsh_brake")

    # Sharp turn
    if abs(accy) > 2 and abs(gz) > 2:
        events.append("sharp_turn")

    # Pothole
    if abs(accz) > 3:
        events.append("pothole")

    # Tip over
    if accz < -2 and (abs(gx) > 3 or abs(gy) > 3):
        events.append("tip_over")

    # Aggressive corner
    if abs(accy) > 2 and abs(gx) > 3:
        events.append("aggressive_corner")

    # Wheelie
    if accx > 3 and accz < -1:
        events.append("wheelie")

    return events