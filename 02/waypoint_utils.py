from waypoint_color import WaypointColor


def getForwardWaypointColor(waypointColor: WaypointColor):
    match waypointColor:
      case WaypointColor.RED:
        return WaypointColor.ORANGE
      case WaypointColor.ORANGE:
        return WaypointColor.YELLOW
      case WaypointColor.YELLOW:
        return WaypointColor.GREEN
      case WaypointColor.GREEN:
        return WaypointColor.BLUE
      case WaypointColor.BLUE:
        return WaypointColor.VIOLET
      case WaypointColor.VIOLET:
        return WaypointColor.RED
