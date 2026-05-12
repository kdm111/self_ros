from my_first_package_msgs.srv import MultiSpawn
from turtlesim.srv import TeleportAbsolute
from turtlesim.srv import Spawn

import time 
import rclpy as rp
import numpy as np
from rclpy.node import Node

class MultiSpawning(Node):
    def __init__(self):
        super().__init__("multi_spwan")
        # 1. 커스텀 서비스(MultiSpawn) 서버 생성
        self.server = self.create_service(
            MultiSpawn,
            "multi_spawn",
            self.callback_service
        )
        # 순간 이동 및 생성 클라이언트 생성
        self.teleport = self.create_client(
            TeleportAbsolute,
            "/turtle1/teleport_absolute"
        )
        self.spawn = self.create_client(
            Spawn, 
            "/spawn"
        )

        self.req_teleport = TeleportAbsolute.Request()
        self.req_spawn = Spawn.Request()

        # 시뮬레이터의 중심 좌표
        self.center_x = 5.54
        self.center_y = 5.54

    # 거북이들이 위치할 원형 좌표를 계산
    def calc_position(self, n, r):
        gap_theta = 2 * np.pi / n  # 거북이 간의 각도 간격 (2π / N)
        theta = [gap_theta * i for i in range(n)]
        x = [r * np.cos(th) for th in theta]
        y = [r * np.sin(th) for th in theta]
        
        return x, y, theta

    # 클라이언트의 요청이 들어오면 실행되는 콜백 함수
    def callback_service(self, request, response):
       # 요청받은 거북이 수(num)와 반지름 3을 입력하여 좌표 계산
        x, y, theta = self.calc_position(request.num, 3)

        # 계산된 좌표에 거북이들을 하나씩 생성(Spawn)
        for n in range(len(theta)):
            self.req_spawn.x = x[n] + self.center_x
            self.req_spawn.y = y[n] + self.center_y
            self.req_spawn.theta = theta[n]
            self.spawn.call_async(self.req_spawn)
            time.sleep(0.1)

        # 계산된 좌표 배열들을 응답(Response) 데이터로 반환
        response.x = x
        response.y = y
        response.theta = theta

        return response

def main(args=None):
    rp.init(args=args)
    multi_spawn = MultiSpawning()
    rp.spin(multi_spawn)

    multi_spawn.destroy_node()
    rp.shutdown()

if __name__ == "__main__":
    main()