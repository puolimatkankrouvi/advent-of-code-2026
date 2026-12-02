from input_reader import InputReader
from robot import Robot
from waypoint_color import WaypointColor


def determineDistanceBasedOnInput():
    inputReader = InputReader('my_input.txt')
    nextWaypoints: [WaypointColor] = inputReader.readNextWaypoints()
    robot = Robot(WaypointColor.RED)
    for nextWaypoint in nextWaypoints:
        robot.move(nextWaypoint)
    print(robot.currentDistance)


def main():
    determineDistanceBasedOnInput()
    

if __name__ == '__main__':
    main()