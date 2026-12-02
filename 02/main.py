from input_reader import InputReader
from robot import Robot
from waypoint_color import WaypointColor


def main():
    inputReader = InputReader('input3.txt')
    nextWaypoints: [WaypointColor] = inputReader.readNextWaypoints()
    robot = Robot(WaypointColor.RED)
    for nextWaypoint in nextWaypoints:
        robot.move(nextWaypoint)
    print(robot.currentDistance)
    

if __name__ == '__main__':
    main()