# 이 패키지를 어떻게 빌드할 것인지 적어놓은 레시피 파일.
# 커스텀 메시지와 서비스는 ros2가 읽어 파이썬용/c++용 코드로 자동변환해야 한다.
# 변환을 위해 c++빌드 기반인 ament_cmake가 필요하고 .msg와 .srv를 읽어서 통신용 코드로 변환하라는 명령을 레시피에 추가해야 한다.

# 기본설정 및 패키지 이름
cmake_minimum_required(VERSION 3.8)
project(my_first_package_msgs)

# 컴파일러 경고 옵션
if(CMAKE_COMPILER_IS_GNUCXX OR CMAKE_CXX_COMPILER_ID MATCHES "Clang")
  add_compile_options(-Wall -Wextra -Wpedantic)
endif()

# find dependencies
# 기본 빌드 도구인 ament_cmake를 반드시 추가해야 한다.

# find_package(ament_cmake REQUIRED)
find_package(rosidl_default_generators REQUIRED)
rosidl_generate_interfaces(${PROJECT_NAME}
  "msg/CmdAndPoseVel.msg"
  "srv/MultiSpawn.srv"
  "action/DistTurtle.action"
)
# uncomment the following section in order to fill in
# further dependencies manually.
# find_package(<dependency> REQUIRED)

# 코드 테스트 및 검사 생성
if(BUILD_TESTING)
  find_package(ament_lint_auto REQUIRED)
  # the following line skips the linter which checks for copyrights
  # comment the line when a copyright and license is added to all source files
  set(ament_cmake_copyright_FOUND TRUE)
  # the following line skips cpplint (only works in a git repo)
  # comment the line when this package is in a git repo and when
  # a copyright and license is added to all source files
  set(ament_cmake_cpplint_FOUND TRUE)
  ament_lint_auto_find_test_dependencies()
endif()

ament_package()
