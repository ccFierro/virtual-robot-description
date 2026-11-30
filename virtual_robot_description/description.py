"""Genera el URDF desde el único YAML físico y visual del robot."""
from pathlib import Path

from ament_index_python.packages import get_package_share_directory
import xacro
import yaml


def load_robot(path: str) -> dict:
    robot = yaml.safe_load(Path(path).read_text(encoding="utf-8"))
    if not isinstance(robot, dict):
        raise ValueError("robot.yaml debe contener un mapa")
    return robot


def robot_description(path: str) -> str:
    robot = load_robot(path)
    xacro_file = Path(get_package_share_directory("virtual_robot_description")) / "urdf/robot.urdf.xacro"
    lidar = robot["lidar_xyz_m"]
    mappings = {"robot_name": str(robot["name"]),
                "color_rgba": " ".join(str(value) for value in robot["color_rgba"]),
                "chassis_shape": str(robot["chassis_shape"]),
                "lidar_x": str(lidar[0]), "lidar_y": str(lidar[1]), "lidar_z": str(lidar[2])}
    for key in ("chassis_diameter_m", "chassis_length_m", "chassis_width_m",
                "chassis_height_m", "wheel_radius_m", "wheel_separation_m"):
        mappings[key] = str(robot[key])
    return xacro.process_file(str(xacro_file), mappings=mappings).toxml()
