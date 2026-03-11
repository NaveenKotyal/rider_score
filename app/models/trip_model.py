class Trip:

    def __init__(self, vehicle_id, start_odometer):

        self.vehicle_id = vehicle_id
        self.start_odometer = start_odometer
        self.last_odometer = start_odometer

        self.events = {

        "harsh_accel": 0,
        "harsh_brake": 0,
        "sharp_turn": 0,
        "pothole": 0,

        "crash": 0,
        "tip_over": 0,
        "wheelie": 0,
        "aggressive_corner": 0
        }

        self.active = True