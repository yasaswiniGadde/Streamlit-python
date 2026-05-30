def calculate_score(
        total_wait,
        operator_delay,
        network_delay,
        weights
):

    return (
        weights["individual"] * total_wait
        +
        weights["operator"] * operator_delay
        +
        weights["overall"] * network_delay
    )