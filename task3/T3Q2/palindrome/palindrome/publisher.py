import rclpy
from rclpy.node import Node
from rt2_msgs.msg import RT2String

class StringPublisher(Node):
    def __init__(self):
        super().__init__('string_publisher')
        self.publisher = self.create_publisher(RT2String, '/string_input', 10)

    def publish_string(self):
        msg = RT2String()
        msg.data = input("Enter string: ")
        self.publisher.publish(msg)
        self.get_logger().info(f'Published: {msg.data}')

def main(args=None):
    rclpy.init(args=args)
    node = StringPublisher()
    try:
        while rclpy.ok():
            node.publish_string()
    except KeyboardInterrupt:
        pass
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
