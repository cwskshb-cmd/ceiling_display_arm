# 5일차 개발 환경 명세 — 천장형 디스플레이 로봇팔

> Stage 03 Design · 작성/자체 검토: 프로젝트 담당자(1인) · 상태: 작성(일부 버전 확인 대기) · v0.1

## 1. 개발 환경

본 프로젝트는 학습한 로봇 소프트웨어 기술을 활용하여 천장형 디스플레이 로봇팔을 설계·구현한다. Python으로 목표 자세 계산·역기구학·안전 검사·제어를 개발하고, MuJoCo로 로봇의 구조와 물리 동작을 확인한다. ROS 2는 입력·목표 계산·로봇 제어 기능을 노드로 분리하고 통신하는 데 **활용할 계획**이다.

| 항목 | 환경 및 계획 | 확인 상태 |
|---|---|---|
| 운영체제 | Windows | 사용 중 |
| 코드 편집기 | VS Code | 사용 중 |
| 프로그래밍 언어 | Python | 사용 중; 정확한 버전은 `python --version`으로 확인 |
| Python 프로젝트 관리 | 기존 `pyproject.toml`, `pip install -e .` | 기존 프로젝트 실행 방식 |
| 시뮬레이터 | MuJoCo (Windows에서 실행) | Viewer 실행 확인; 버전 확인 필요 |
| 모델 형식 | MJCF (`.xml`) | `scenes/display_arm.xml` |
| 로봇 미들웨어 | ROS 2 | **활용 예정**; 배포판/버전 확인 필요 |
| ROS 2 실행 환경 | Docker 컨테이너 | 활용 예정; 이미지·배포판 확인 필요 |
| 노드 간 인터페이스 | ROS 2 토픽/메시지 활용 검토 | 세부 타입·주기 미확정 |
| Windows–Docker 연동 | ROS 2 ↔ MuJoCo 데이터 전달 방식 설계 | **미구현·미검증** |
| 주요 라이브러리 | NumPy, MuJoCo, pytest 등 필요에 따라 사용 | 실제 버전 추후 기록 |
| 저장소 | GitHub | 프로젝트 파일 및 산출물 관리 |

## 2. 역할 분담

- **Windows + VS Code:** 소스 코드 편집, MuJoCo 장면 및 물리 시뮬레이션 실행
- **Docker + ROS 2:** 가상 얼굴 입력, 목표 자세 계산, 제어 등 노드 실행 계획
- **Python:** 수학 계산, IK, 안전 판정, 구동 로직 및 검증 코드
- **GitHub:** 문서·모델·소스 코드 버전 관리 및 제출

## 3. 예상 데이터 흐름(설계안)

`얼굴 위치·회전 입력 → ROS 2 입력 노드 → 목표 자세 계산 노드 → IK/안전/제어 노드 → Windows–Docker 연동부 → Windows MuJoCo → 로봇 상태 피드백 → 오차 판정·로그`

| 데이터 | 단위/표현(초안) | 비고 |
|---|---|---|
| 얼굴 입력 | 위치 m, roll/pitch/yaw ° | 사람이 가상 수치 입력 |
| ROS 2 내부 회전 | rad 또는 quaternion | 송수신 시 기준·좌표계 통일 |
| 목표 화면 자세 | 위치 m, quaternion | 얼굴 정면 0.40m |
| 관절 상태·명령 | rad, rad/s 또는 구동 입력 | 제어 형식 추후 설계 |
| 안전·평가 | 거리 m, 각도 °, 시간 s, 충돌 여부 | 0.10m 이격 등 검사 |

**미확정:** ROS 2 배포판/컨테이너 이미지, MuJoCo 버전, 호스트–컨테이너 통신 브리지, 메시지 타입·주기·지연 허용치. 확정 전에는 정상 연동을 주장하지 않는다.

## 4. 환경 확인 명령(참고)

Windows PowerShell에서 프로젝트 폴더를 연 뒤 실행:

```powershell
python --version
python -c "import mujoco; print(mujoco.__version__)"
docker --version
```

Docker 컨테이너에 접속한 뒤 ROS 2 배포판 확인(ROS 2 환경이 설정된 셸):

```bash
printenv ROS_DISTRO
```

결과를 확인한 뒤 위 표의 버전 및 상태를 갱신한다.
