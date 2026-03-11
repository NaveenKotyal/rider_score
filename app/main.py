from fastapi import FastAPI
from app.services.trip_manager import TripManager
from app.services.telemetry_service import fetch_vehicle_data

app = FastAPI()

trip_manager = TripManager()


@app.get("/process/{imei}")
def process_vehicle(imei):

    data = fetch_vehicle_data(imei)

    trip_manager.process_telemetry(data)

    profile = trip_manager.rider_profiles.get(imei)

    if not profile:
        return {"message":"no trips yet"}

    return {

        "vehicle": imei,
        "last_trip_score": profile.last_trip_score,
        "lifetime_score": profile.lifetime_score,
        "total_trips": profile.total_trips
    }
    
    
@app.get("/test-heavy-trip")
def test_heavy_trip():

    vehicle = "TEST_HEAVY"

    fake_data = [

        # Trip Start
        {"IMEI":vehicle,"Ignition_Switch":"ON","ODOTotalDistance":100,"Acc_X":0,"Acc_Y":0,"Acc_Z":1,"Gyro_X":0,"Gyro_Y":0,"Gyro_Z":0},

        # harsh acceleration
        {"IMEI":vehicle,"Ignition_Switch":"ON","ODOTotalDistance":101,"Acc_X":4,"Acc_Y":0,"Acc_Z":1,"Gyro_X":0,"Gyro_Y":0,"Gyro_Z":1},

        # harsh braking
        {"IMEI":vehicle,"Ignition_Switch":"ON","ODOTotalDistance":102,"Acc_X":-4,"Acc_Y":0,"Acc_Z":1,"Gyro_X":0,"Gyro_Y":0,"Gyro_Z":1},

        # sharp turn
        {"IMEI":vehicle,"Ignition_Switch":"ON","ODOTotalDistance":103,"Acc_X":0,"Acc_Y":3,"Acc_Z":1,"Gyro_X":0,"Gyro_Y":0,"Gyro_Z":3},

        # pothole
        {"IMEI":vehicle,"Ignition_Switch":"ON","ODOTotalDistance":104,"Acc_X":0,"Acc_Y":0,"Acc_Z":4,"Gyro_X":0,"Gyro_Y":0,"Gyro_Z":0},

        # aggressive riding
        {"IMEI":vehicle,"Ignition_Switch":"ON","ODOTotalDistance":105,"Acc_X":3,"Acc_Y":3,"Acc_Z":1,"Gyro_X":1,"Gyro_Y":1,"Gyro_Z":3},

        # zig-zag
        {"IMEI":vehicle,"Ignition_Switch":"ON","ODOTotalDistance":106,"Acc_X":0,"Acc_Y":3,"Acc_Z":1,"Gyro_X":0,"Gyro_Y":0,"Gyro_Z":3},

        {"IMEI":vehicle,"Ignition_Switch":"ON","ODOTotalDistance":107,"Acc_X":0,"Acc_Y":-3,"Acc_Z":1,"Gyro_X":0,"Gyro_Y":0,"Gyro_Z":-3},

        # harsh acceleration again
        {"IMEI":vehicle,"Ignition_Switch":"ON","ODOTotalDistance":108,"Acc_X":4,"Acc_Y":0,"Acc_Z":1,"Gyro_X":0,"Gyro_Y":0,"Gyro_Z":1},

        # harsh braking again
        # {"IMEI":vehicle,"Ignition_Switch":"ON","ODOTotalDistance":109,"Acc_X":-4,"Acc_Y":0,"Acc_Z":1,"Gyro_X":0,"Gyro_Y":0,"Gyro_Z":1},

        # Trip End
        {"IMEI":vehicle,"Ignition_Switch":"OFF","ODOTotalDistance":110,"Acc_X":0,"Acc_Y":0,"Acc_Z":1,"Gyro_X":0,"Gyro_Y":0,"Gyro_Z":0}
    ]

    for d in fake_data:
        trip_manager.process_telemetry(d)

    profile = trip_manager.rider_profiles[vehicle]

    return {
        "last_trip_score": profile.last_trip_score,
        "lifetime_score": profile.lifetime_score,
        "total_trips": profile.total_trips
    }