import rclpy as rp
from rclpy.node import Node

# 기본 제공되는 토픽 메시지 타입
from turtlesim.msg import Pose
from geometry_msgs.msg import Twist

# 우리가 만든 커스텀 메시지 타입 불러오기
from my_first_package_msgs.msg import CmdAndPoseVel

class CmdAndPose(Node):
    def __init__(self):
        # 💡 누락되었던 초기화 코드 추가
        super().__init__("turtle_cmd_pose")
        
        # 위치 정보를 받는 구독자 생성
        self.sub_pose = self.create_subscription(
            Pose, "/turtle1/pose", self.callback_pose, 10
        )
        
        # 속도 명령을 받는 구독자 생성
        self.sub_cmdvel = self.create_subscription(
            Twist, "/turtle1/cmd_vel", self.callback_cmd, 10
        )

        # 새로운 토픽(/cmd_and_pose)을 발행할 타이머와 퍼블리셔 생성
        self.timer_period = 1.0 # 1hz
        # 💡 오타 수정 (tiemr_callback -> timer_callback)
        self.timer = self.create_timer(self.timer_period, self.timer_callback)
        
        self.publisher = self.create_publisher(
            CmdAndPoseVel, "/cmd_and_pose", 10 # queue 사이즈
        )
        
        # 데이터를 담을 커스텀 메시지 객체 생성
        self.cmd_pose = CmdAndPoseVel()

    def callback_pose(self, msg):
        self.cmd_pose.pose_x = msg.x
        self.cmd_pose.pose_y = msg.y
        # 💡 누락되었던 속도 정보 할당 추가
        self.cmd_pose.linear_vel = msg.linear_velocity
        self.cmd_pose.angular_vel = msg.angular_velocity

    def callback_cmd(self, msg):
        self.cmd_pose.cmd_vel_linear = msg.linear.x
        self.cmd_pose.cmd_vel_angular = msg.angular.z

    # 💡 누락되었던 타이머 발행 콜백 함수 추가
    def timer_callback(self):
        self.publisher.publish(self.cmd_pose)


def main(args=None):
    rp.init(args=args)
    turtle_cmd_pose_node = CmdAndPose()
    rp.spin(turtle_cmd_pose_node)
    
    turtle_cmd_pose_node.destroy_node()
    rp.shutdown()

if __name__ == "__main__":
    main()