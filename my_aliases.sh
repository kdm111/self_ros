alias cw='cd /workspaces/self_ws/; colcon build --symlink-install; source ./install/setup.bash;'

# 특정 패키지 빌드 + 성공 시 자동 source 적용 (사용법: cws 패키지명)
cws() {
    if [ -z "$1" ]; then
        echo "🚨 패키지 이름을 입력해주세요! (예: cws my_pkg)"
        return 1
    fi

    echo "🚀 [$1] 패키지만 빌드를 시작합니다..."
    colcon build --symlink-install --packages-select "$1"

    # 빌드가 성공적으로 끝났을 때만(에러 코드 0) source 실행
    if [ $? -eq 0 ]; then
        source install/setup.bash
        echo "✅ [$1] 빌드 및 환경 적용(source) 완료!"
    else
        echo "❌ [$1] 빌드 중 에러가 발생했습니다."
    fi
}

alias cs='cd /workspaces/self_ws; source install/setup.bash'
alias sb='source ~/.bashrc'


alias ws='cd /workspaces/self_ws;'

alias cleanw='cd /workspaces/self_ws && rm -rf build/ install/ log/ && echo "🧹 클린 완료"'



source /opt/ros/jazzy/setup.bash
[ -f /workspaces/self_ws/install/setup.bash ] && source /workspaces/self_ws/install/setup.bash