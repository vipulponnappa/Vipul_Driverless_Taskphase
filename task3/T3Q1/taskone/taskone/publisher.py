import rclpy
from rclpy.node import Node
from taskone_msgs.msg import TaskOne

class TaskOnePublisher(Node):
    def __init__(self):
        super().__init__('taskone_publisher')
        self.publisher_ = self.create_publisher(TaskOne, '/taskone', 10)

    def publish_data(self):
        msg = TaskOne()
        msg.ang_vel = float(input("Enter angular velocity: "))
        msg.radius = float(input("Enter radius: "))
        self.publisher_.publish(msg)
        self.get_logger().info(f'Published: ang_vel={msg.ang_vel}, radius={msg.radius}')

def main(args=None):
    rclpy.init(args=args)
    node = TaskOnePublisher()
    try:
        while rclpy.ok():
            node.publish_data()
    except KeyboardInterrupt:
        pass
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
