import math
import time
import rclpy as rp

from rclpy.action import ActionServer
from rclpy.executors import MultiThreadedExecutor
from rclpy.node import Node

from turtlesim.msg import Pose
from geometry_msgs.msg import Twist
from my_first_package_msgs.action import DistTurtle


# 이전 subscriber 노드 불러오기
from my_first_package.my_subscriber import TurtlesimSubscriber

class TurtleSub_Action(TurtlesimSubscriber):
    def __init__(self, ac_server):
        super().__init__()
        self.ac_server = ac_server # 액션 서버 객체를 전달받음

    def callback(self, msg):
        # 수신한 거북이의 실시간 위치를 액션 서버의 변수에 계속 갱신
        self.ac_server.current_pose = msg

class DistTurtleServer(Node):
    def __init__(self):
        super().__init__("dist_turtle_action_server")
        self.total_dist = 0.0
        self.is_first_time = True
        self.current_pose = Pose()
        self.previous_pose = Pose()
    
        self.publisher = self.create_publisher(
            Twist,
            "/turtle1/cmd_vel",
            10
        )
        self.action_server = ActionServer(
            self,
            DistTurtle,
            "dist_turtle",
            self.execute_callback
        )

        self.get_logger().info('Dist turtle action server is started')
    
    # 두 위치 사이의 유클리드 거리 계산 (math.sqrt)
    def calc_diff_pose(self):
        if self.is_first_time:
            self.previous_pose.x = self.current_pose.x
            self.previous_pose.y = self.current_pose.y
            self.is_first_time = False

        diff_dist = math.sqrt((self.current_pose.x - self.previous_pose.x)**2 + \
                              (self.current_pose.y - self.previous_pose.y)**2)
        self.previous_pose = self.current_pose
        return diff_dist
    
    def execute_callback(self, goal_handle):
        # 피드백 생성
        feedback_msg = DistTurtle.Feedback()
        # 인터페이스 불러와 요청값 삽입
        msg = Twist()
        msg.linear.x = goal_handle.request.linear_x
        msg.angular.z = goal_handle.request.angular_z
        
        # 목표 거리까지 무한 루프
        while True:
            self.total_dist += self.calc_diff_pose()
            feedback_msg.remained_dist = goal_handle.request.dist - self.total_dist
            
            # 클라이언트에 실시간 피드백 전송
            goal_handle.publish_feedback(feedback_msg)
            # 거북이 이동 명령 전송
            self.publisher.publish(msg)

            time.sleep(0.01)

            if feedback_msg.remained_dist < 0.2:
                break

        goal_handle.succeed()

        result = DistTurtle.Result()
        result.pos_x = self.current_pose.x
        result.pos_y = self.current_pose.y
        result.pos_theta = self.current_pose.theta
        result.result_dist = self.total_dist

        # 변수 초기화
        self.total_dist = 0.0
        self.is_first_time = True

        return result



def main(args=None):
    rp.init(args=args)

    # 멀티스레드 실행기 생성
    executor = MultiThreadedExecutor()

    ac = DistTurtleServer()
    sub = TurtleSub_Action(ac)
    
    # 실행기에 두 노드를 모두 추가해 병렬 실행
    executor.add_node(sub)
    executor.add_node(ac)
    
    try:
        executor.spin()
    finally:
        executor.shutdown()
        sub.destroy_node()
        ac.destroy_node()
        rp.shutdown()
    
if __name__ == "__main__":
    main()