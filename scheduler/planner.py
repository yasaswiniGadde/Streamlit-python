from itertools import combinations

MAX_RANGE = 240

STATIONS = [
    ("A",100),
    ("B",220),
    ("C",320),
    ("D",440)
]

END_DISTANCE = 540


def generate_valid_plans():

    valid_plans = []

    for size in range(2,5):

        for combo in combinations(STATIONS,size):

            checkpoints=[0]

            checkpoints.extend(
                [x[1] for x in combo]
            )

            checkpoints.append(
                END_DISTANCE
            )

            valid=True

            for i in range(len(checkpoints)-1):

                gap=checkpoints[i+1]-checkpoints[i]

                if gap > MAX_RANGE:
                    valid=False

            if valid:

                valid_plans.append(
                    [x[0] for x in combo]
                )

    return valid_plans