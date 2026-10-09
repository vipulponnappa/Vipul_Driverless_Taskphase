import rclpy
from rclpy.node import Node
from rt2_msgs.msg import RT2String

class Checker(Node):
    def __init__(self):
        super().__init__('checker')
        self.string_sub = self.create_subscription(RT2String, '/string_input', self.string_callback, 10)
        self.result_pub = self.create_publisher(RT2String, '/result', 10)
        self.reply_sub = self.create_subscription(RT2String, '/reply', self.reply_callback, 10)

    def string_callback(self, msg):
        is_palindrome = 0
        if msg.data == msg.data[::-1]:
            is_palindrome = 1
        out = RT2String()
        out.data = str(is_palindrome)
        self.result_pub.publish(out)
        self.get_logger().info(
            f'Input: {msg.data} → Palindrome: {"True" if is_palindrome else "False"}')

    def reply_callback(self, msg):
        self.get_logger().info(f'Received reply from Node 3: {msg.data}')

def main(args=None):
    rclpy.init(args=args)
    node = Checker()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()

