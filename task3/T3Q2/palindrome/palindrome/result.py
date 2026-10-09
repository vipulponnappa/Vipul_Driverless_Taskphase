import rclpy
from rclpy.node import Node
from rt2_msgs.msg import RT2String

class Result(Node):
    def __init__(self):
        super().__init__('result')
        self.result_sub = self.create_subscription(RT2String, 'result', self.result_callback, 10)
        self.reply_pub = self.create_publisher(RT2String, 'reply', 10)

    def result_callback(self, msg):
        reply = RT2String()
        reply.data = "Yes" if msg.data == '1' else "No"
        self.reply_pub.publish(reply)
        self.get_logger().info(f'Result received: {msg.data} → Sent reply: {reply.data}')

def main(args=None):
    rclpy.init(args=args)
    node = Result()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
