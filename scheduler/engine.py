from scheduler.planner import generate_valid_plans
from scheduler.models import *
from scheduler.scoring import calculate_score

STATION_DISTANCE = {
    "A":100,
    "B":220,
    "C":320,
    "D":440
}

CHARGE_TIME = 25


class SchedulerEngine:

    def __init__(self, scenario):

        self.scenario=scenario

        self.station_available = {
            "A":0,
            "B":0,
            "C":0,
            "D":0
        }

        self.station_usage = {
            "A":[],
            "B":[],
            "C":[],
            "D":[]
        }

    def simulate_plan(self,bus,plan):

        current_time=bus["departure"]

        current_distance=0

        events=[]

        total_wait=0

        for station in plan:

            distance=STATION_DISTANCE[station]

            travel=distance-current_distance

            arrival=current_time+travel

            charge_start=max(
                arrival,
                self.station_available[station]
            )

            wait=charge_start-arrival

            charge_end=charge_start+25

            total_wait += wait

            events.append(
                ChargingEvent(
                    station,
                    arrival,
                    charge_start,
                    charge_end,
                    wait
                )
            )

            current_time=charge_end
            current_distance=distance

        arrival_destination=current_time + (
            540-current_distance
        )

        return BusSchedule(
            bus_id=bus["id"],
            operator=bus["operator"],
            direction=bus["direction"],
            plan=plan,
            events=events,
            total_wait=total_wait,
            arrival_time=arrival_destination
        )

    def run(self):

        weights=self.scenario["weights"]

        results=[]

        buses=sorted(
            self.scenario["buses"],
            key=lambda x:x["departure"]
        )

        for bus in buses:

            best_schedule=None

            best_score=float("inf")

            for plan in generate_valid_plans():

                schedule=self.simulate_plan(
                    bus,
                    plan
                )

                score=calculate_score(
                    schedule.total_wait,
                    schedule.total_wait,
                    schedule.total_wait,
                    weights
                )

                if score < best_score:

                    best_score=score

                    best_schedule=schedule

            results.append(
                best_schedule
            )

            for event in best_schedule.events:

                self.station_available[
                    event.station
                ]=event.charge_end

                self.station_usage[
                    event.station
                ].append({
                    "Bus":best_schedule.bus_id,
                    "Arrival":event.arrival,
                    "Charge Start":event.charge_start,
                    "Charge End":event.charge_end,
                    "Wait":event.wait
                })

        return results,self.station_usage