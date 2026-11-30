from pathlib import Path

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, OpaqueFunction
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node

from virtual_robot_description.description import robot_description


def start(context):
    path = LaunchConfiguration("robot_config_path").perform(context)
    return [Node(package="robot_state_publisher", executable="robot_state_publisher",
                 name="robot_state_publisher", parameters=[{
                     "robot_description": robot_description(path), "use_sim_time": True}])]


def generate_launch_description():
    default = Path(get_package_share_directory("virtual_robot_description")) / "config/robot.yaml"
    return LaunchDescription([
        DeclareLaunchArgument("robot_config_path", default_value=str(default)),
        OpaqueFunction(function=start),
    ])
