from dataclasses import dataclass

from waypoint_color import WaypointColor


@dataclass
class InputReader:
    fileName: str

    def readNextWaypoints(self) -> [WaypointColor]:
        with open(self.fileName, 'r') as file:
            # Remove newline from the end
            content: str = file.read().strip()
        
        nextWaypoints: [WaypointColor] = []
        for character in content:
            waypointColor = WaypointColor(character)
            nextWaypoints.append(waypointColor)
        return nextWaypoints
