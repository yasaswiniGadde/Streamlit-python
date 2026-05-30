from dataclasses import dataclass

@dataclass
class ChargingEvent:

    station:str

    arrival:int

    charge_start:int

    charge_end:int

    wait:int


@dataclass
class BusSchedule:

    bus_id:str

    operator:str

    direction:str

    plan:list

    events:list

    total_wait:int

    arrival_time:int