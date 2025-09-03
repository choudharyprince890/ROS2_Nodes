# import rclpy
# from rclpy.node import Node
# from geometry_msgs.msg import Twist
# import time

# class CircleTurtle(Node):
#     def __init__(self):
#         super().__init__('circle_turtle')
#         self.publisher_ = self.create_publisher(Twist, '/turtle1/cmd_vel', 10)

#     def move_circle(self, linear_speed=15.0, angular_speed=4.0, duration=1.0):
#         msg = Twist()
#         msg.linear.x = linear_speed
#         msg.angular.z = angular_speed

#         start = time.time()
#         while time.time() - start < duration:
#             self.publisher_.publish(msg)
#             self.get_logger().info(f"Moving in circle: linear={linear_speed}, angular={angular_speed}")
#             time.sleep(0.1)

#         # stop turtle
#         msg.linear.x = 0.0
#         msg.angular.z = 0.0
#         self.publisher_.publish(msg)
#         self.get_logger().info("Circle motion finished")

# def main(args=None):
#     rclpy.init(args=args)
#     node = CircleTurtle()
#     node.move_circle(linear_speed=15.0, angular_speed=8.0, duration=8.0)
#     node.destroy_node()
#     rclpy.shutdown()

# if __name__ == '__main__':
#     main()
import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
from turtlesim.srv import TeleportAbsolute
from turtlesim.action import RotateAbsolute
from rclpy.action import ActionClient
import time

class TriangleTurtle(Node):
    def __init__(self):
        super().__init__('triangle_turtle')

        # Publisher (topic)
        self.publisher_ = self.create_publisher(Twist, '/turtle1/cmd_vel', 10)

        # Service client
        self.teleport_client = self.create_client(TeleportAbsolute, '/turtle1/teleport_absolute')

        # Action client
        self.rotate_client = ActionClient(self, RotateAbsolute, '/turtle1/rotate_absolute')

    def teleport_start(self, x=2.0, y=2.0, theta=0.0):
        """Teleport turtle to start position (service call)."""
        while not self.teleport_client.wait_for_service(timeout_sec=1.0):
            self.get_logger().info("Waiting for teleport service...")

        req = TeleportAbsolute.Request()
        req.x = x
        req.y = y
        req.theta = theta

        self.teleport_client.call_async(req)
        self.get_logger().info("Teleported turtle to start position")

    def rotate(self, angle):
        """Rotate turtle (action call)."""
        self.get_logger().info(f"Rotating to {angle} radians")
        goal_msg = RotateAbsolute.Goal()
        goal_msg.theta = angle

        self.rotate_client.wait_for_server()
        send_goal_future = self.rotate_client.send_goal_async(goal_msg)
        rclpy.spin_until_future_complete(self, send_goal_future)
        goal_handle = send_goal_future.result()

        result_future = goal_handle.get_result_async()
        rclpy.spin_until_future_complete(self, result_future)
        self.get_logger().info("Rotation done!")

    def forward(self, duration=2.0, speed=2.0):
        """Move forward using topic publishing."""
        msg = Twist()
        msg.linear.x = speed
        start = time.time()
        while time.time() - start < duration:
            self.publisher_.publish(msg)
            time.sleep(0.1)

        msg.linear.x = 0.0
        self.publisher_.publish(msg)

    def draw_triangle(self):
        """Draw a triangle using service + action + topic."""
        self.teleport_start()  # start position
        for i in range(3):
            self.forward(duration=2.0, speed=2.0)
            self.rotate(angle=(i+1) * 2.094)  # ~120° in radians

def main(args=None):
    rclpy.init(args=args)
    node = TriangleTurtle()
    node.draw_triangle()
    node.destroy_node()
    rclpy.shutdown()

if __name__ == "__main__":
    main()
