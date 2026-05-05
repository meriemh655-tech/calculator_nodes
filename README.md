# Calculator Service - ROS 2

Service ROS 2 qui effectue des operations arithmetiques (add, sub, mul, div).

## Compilation
cd ~/ros2_ws
colcon build --packages-select calculator_pkg calculator_nodes
source install/setup.bash

## Lancement
Terminal 1 : ros2 run calculator_nodes calc_server
Terminal 2 : ros2 run calculator_nodes calc_client

## Tester manuellement
ros2 service call /calculate calculator_pkg/srv/Calc "{a: 10.0, b: 3.0, op: 'div'}"
