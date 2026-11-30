# virtual-robot-description

Módulo educativo ROS 2 Jazzy 0.2.0. Ubuntu Server 24.04 ARM64 y Python 3.12. Requiere servidor `ros2-virtual-lab` con protocolo V2; V0.1 permanece disponible para el cliente antiguo.

## 1. Objetivo del paquete

Genera URDF desde Xacro y robot.yaml, y lanza robot_state_publisher.

## 2. Función dentro del robot

La geometría visual cambia; la colisión física V0.1 conserva un cilindro de 0,18 m hasta la segunda etapa física. Use el mismo YAML en Connection y Bringup.

## 3. Diagrama de comunicación

```text
robot.yaml → Xacro → robot_state_publisher → /robot_description y TF base_footprint → base_link → ruedas/láser
```

## 4. Dependencias y requisitos previos

Requiere xacro, robot_state_publisher, python3-yaml y ament_index_python. Clone primero las dependencias de la sección 4. En la Raspberry cargue solo `/opt/ros/jazzy/setup.bash` antes de compilar. No cargue simultáneamente el workspace V0.1.

## 5. Tópicos publicados

/robot_description y /tf_static mediante robot_state_publisher.

## 6. Tópicos suscritos

/joint_states cuando está instalado Encoders.

## 7. Parámetros

robot_config_path; en robot.yaml: nombre, color_rgba, chassis_shape, dimensiones, lidar_xyz_m, wheel_radius_m, wheel_separation_m y encoder_ticks_per_rev. Los valores iniciales están en `config/` cuando corresponde. La configuración física integrada reside en `virtual-robot-description/config/robot.yaml`.

## 8. Descarga mediante git clone

En una terminal **Linux de la Raspberry**:

```bash
mkdir -p ~/ros2_ws/src
cd ~/ros2_ws
git clone https://github.com/ccFierro/virtual-robot-description.git src/virtual-robot-description
```

Para Bringup revise la matriz de dependencias de la guía general antes de compilar.

## 9. Instalación de dependencias mediante rosdep

Desde `~/ros2_ws`:

```bash
source /opt/ros/jazzy/setup.bash
rosdep install --from-paths src --ignore-src -y
rosdep check --from-paths src --ignore-src
```

No continúe si `rosdep check` informa una dependencia sin resolver.

## 10. Compilación mediante colcon

Desde `~/ros2_ws`:

```bash
colcon build --symlink-install --packages-select virtual_robot_description
```

## 11. Carga del workspace

En **cada nueva terminal Linux**:

```bash
source /opt/ros/jazzy/setup.bash
source ~/ros2_ws/install/setup.bash
export ROS_AUTOMATIC_DISCOVERY_RANGE=LOCALHOST
export RMW_IMPLEMENTATION=rmw_cyclonedds_cpp
```

No se añade `~/ros2_ws/install/setup.bash` a `.bashrc`: el docente ejecuta `source` conscientemente.

## 12. Ejecución

Con el entorno anterior cargado y desde `~/ros2_ws`:

```bash
ros2 launch virtual_robot_description description.launch.py robot_config_path:=/home/$USER/ros2_ws/src/virtual-robot-description/config/robot_green_rect.yaml
```

Los nodos que aportan datos deben permanecer activos en otras terminales.

## 13. Comprobación de funcionamiento

En otra terminal Linux, tras cargar el entorno:

```bash
ros2 topic echo --once /robot_description
ros2 node list
ros2 topic info /tf_static -v
```

## 14. Comandos de diagnóstico

Desde `~/ros2_ws`:

```bash
ros2 node list
ros2 topic list
ros2 pkg prefix virtual_robot_description
```

Compruebe también el estado del servidor Windows y `bash ~/ros2-virtual-lab/scripts/check_connection.sh 192.168.1.130 8765` si conserva el repositorio principal en la Raspberry.

## 15. Ejercicio breve de configuración

Compare config/robot_red_round.yaml y config/robot_green_rect.yaml con robot_description.

## 16. Errores frecuentes

Si Xacro falla, compruebe YAML y la instalación del paquete. Reinicie el launch tras editar el YAML. Si `ros2 pkg prefix` no encuentra el paquete, vuelva a compilar y a ejecutar `source ~/ros2_ws/install/setup.bash`. No use `set -u` mientras carga los setup de ROS 2 Jazzy.
