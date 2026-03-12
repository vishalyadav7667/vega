import time

class TrafficController:
    def __init__(self):
        # Two lanes: A (North-South) and B (East-West)
        self.lanes = {
            'A': {'count': 0, 'wait_time': 0, 'emergency': False},
            'B': {'count': 0, 'wait_time': 0, 'emergency': False}
        }
        self.current_green = 'A'  # Start with Lane A

    def update_lane(self, lane, count, emergency=False):
        """Update lane data every cycle"""
        self.lanes[lane]['count'] = count
        self.lanes[lane]['emergency'] = emergency

        # If this lane is NOT getting green, increase its wait time
        if self.current_green != lane:
            self.lanes[lane]['wait_time'] += 1
        else:
            self.lanes[lane]['wait_time'] = 0  # Reset when it gets green

    def decide_green(self):
        """
        GREEDY ALGORITHM - picks best lane at this moment:
        Rule 1: Emergency vehicle? → Instant green
        Rule 2: Most cars wins
        Rule 3: Tie? → Whoever waited longer wins
        """
        # Rule 1: Check emergency first
        for lane, data in self.lanes.items():
            if data['emergency']:
                return lane, f'EMERGENCY VEHICLE in Lane {lane}!'

        # Rule 2 & 3: Score = (vehicle count, wait time)
        best_lane = max(
            self.lanes,
            key=lambda l: (self.lanes[l]['count'], self.lanes[l]['wait_time'])
        )

        count = self.lanes[best_lane]['count']
        wait = self.lanes[best_lane]['wait_time']
        reason = f"{count} vehicles detected, waited {wait}s"

        return best_lane, reason

    def emergency_lane(self):
        """Return lane with emergency vehicle, or None if no emergency."""
        for lane, data in self.lanes.items():
            if data['emergency']:
                return lane
        return None
