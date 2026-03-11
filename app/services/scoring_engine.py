from app.config import PENALTY


def compute_trip_score(events):

    score = 100

    for event, count in events.items():

        if event in PENALTY:

            score -= PENALTY[event] * count

    return max(0, min(score, 100))