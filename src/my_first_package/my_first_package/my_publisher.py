import rclpy as rp
from rclpy.node import Node
from geometry_msgs.msg import Twist # 속도 명령 담는 인터페이스

class TurtlesimPublisher(Node):
    def __init__(self):
        super().__init__('turtlesim_publisher')
        # /turtle1/cmd_vel 토픽에 Twist 타입의 메시지를 보내는 Publisher
        self.publisher = self.create_publisher(
            Twist, # interface 
            '/turtle1/cmd_vel', # address
            10 # buffer size
        )
        
        timer_period = 0.5 # 2Hz 발생 설정
        self.timer = self.create_timer(timer_period, self.timer_callback)

    def timer_callback(self):
        msg = Twist()
        msg.linear.x = 2.0 
        msg.angular.z = 2.0
        self.publisher.publish(msg)


def main(args=None):
    rp.init(args=args)
    turtlesim_publisher = TurtlesimPublisher()
    rp.spin(turtlesim_publisher)

    turtlesim_publisher.destroy_node()
    rp.shutdown()

