from app.models.trip_model import Trip
from app.models.rider_profile import RiderProfile
from app.services.event_engine import detect_events
from app.services.scoring_engine import compute_trip_score


class TripManager:

    def __init__(self):

        self.active_trips = {}
        self.rider_profiles = {}


    def process_telemetry(self, data):

        vehicle = data["IMEI"]
        ignition = str(data.get("Ignition_Switch", "")).strip().upper()
        odometer = float(data["ODOTotalDistance"])
        print("IGNITION:", data.get("Ignition_Switch"))
        print("ODOMETER:", data.get("ODOTotalDistance"))

        if vehicle not in self.rider_profiles:
            self.rider_profiles[vehicle] = RiderProfile()

        # start trip
        if ignition == "ON" and vehicle not in self.active_trips:

            self.active_trips[vehicle] = Trip(vehicle, odometer)

        # active trip
        if ignition == "ON" and vehicle in self.active_trips:

            trip = self.active_trips[vehicle]

            events = detect_events(data)

            for e in events:
                trip.events[e] += 1

            trip.last_odometer = odometer

        # trip end
        if ignition == "OFF" and vehicle in self.active_trips:

            trip = self.active_trips[vehicle]

            distance = trip.last_odometer - trip.start_odometer

            trip_score = compute_trip_score(trip.events)

            profile = self.rider_profiles[vehicle]

            profile.total_trips += 1
            profile.last_trip_score = trip_score
            profile.trip_scores.append(trip_score)

            profile.lifetime_score = sum(profile.trip_scores) / len(profile.trip_scores)

            del self.active_trips[vehicle]
