from dataclasses import dataclass

from waypoint_color import WaypointColor
from waypoint_utils import getForwardWaypointColor


@dataclass
class Robot:
    currentWaypoint: WaypointColor
    currentDistance: int = 0

    def move(self, nextWaypoint: WaypointColor):
        while True:
            self.currentWaypoint = getForwardWaypointColor(self.currentWaypoint)
            self.currentDistance = self.currentDistance + 1
            if self.currentWaypoint.value == nextWaypoint.value:
              break