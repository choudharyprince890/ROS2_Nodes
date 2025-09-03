from launch import LaunchDescription
from launch_ros.actions import Node

TOPIC = 'chatter'

def generate_launch_description():
    talker = Node(
        package="talker_listener",
        executable="talker",
        name="talker_node",
        parameters=[{
            'topic':TOPIC
        }]
    )

    listener = Node(
        package="talker_listener",
        executable="listener",
        name="listener_node",
        parameters=[{
                "topic":TOPIC
            }]
    )

    return LaunchDescription([
        talker,
        listener
    ])

