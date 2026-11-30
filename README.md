# 천장형 디스플레이 로봇팔 — 1~4일차 통합 재작성본

**프로젝트:** 고정형 TV의 공간 점유와 시청 위치 제약을 줄이기 위한 천장형 7자유도 디스플레이 로봇팔.

## 차시별 자료

| 차시 | 교안에 따른 산출물 | 주요 내용 |
|---|---|---|
| 1일차 | `docs/charter.md`, `docs/register.md` | 프로젝트 범위, 플랫폼, 1인 역할, 산출물 관리 |
| 2일차 | `docs/problem.md` | 고정형 TV 문제, 페르소나, As-Is/To-Be, 불편 근거, 로봇 필요성 |
| 3일차 | `docs/requirements.md`, `src/judge.py`, `tests/test_judge.py` | 요구사항 계층, MoSCoW, 수치 경계 판정과 단위 테스트 |
| 4일차 | `docs/scene.md`, `docs/architecture.md`, `scenes/display_arm.xml` | BOM, 아키텍처/ICD, 안전 개념, MJCF 정적 장면 v0 |

## 확정·가정 사양

- 7자유도: Ball(3)–Hinge(1)–Ball(3), 링크 **0.8m×2**.
- 화면 **50×30cm**, 질량 **3kg**, 얼굴에서 시선 전방 **40cm**.
- 목표 위치 오차 ≤**5cm**, 방향 오차 ≤**10°** (Must 목표); 시간 ≤**5초**, 5회 중 ≥**4회** 성공(Should 목표).
- 천장 볼 기울기 ≤**60°**, 힌지 **0~150°**, 손목 볼 초기 제한 없음.
- 보관 시 천장 가까이 접기, 누운 자세+앉은 자세 시험, 인체와 모든 로봇 부분 간 **10cm 이격**, 위험 목표는 거부.
- 신규 얼굴 입력마다 목표 갱신, 이동 중 입력은 기존 목표 취소/안전 감속/새 경로 재검증.
- 천장 높이 **2.4m는 임시 가정**.

## 실행 (Windows PowerShell, 프로젝트 폴더에서)

```powershell
python -m pip install -e .
python -m pytest -q
python src/check_scene.py
python src/view_scene.py
```

- `pytest` 통과는 **숫자 판정과 좌표 변환의 단위 테스트** 통과를 의미할 뿐이다.
- `check_scene.py`는 **MuJoCo가 설치된 환경에서** 모델을 로드하고 관절·치수를 검사한다.
- `view_scene.py`는 **중력이 없는 정적 장면 미리보기**다. 초기 힌지만 약 145° 접어 보인다. IK, 실제 추종 동작, 물리 제어, 안전 보장은 아직 구현되지 않았다.
- MuJoCo Viewer에서 장면이 정상적으로 보이면 **직접 스크린샷을 찍어** `screenshots/display_arm_v0.png`로 저장한다. 이 패키지에는 실제 캡처가 없다.
- 다음 개발 단계에서 중력·액추에이터·IK·충돌 거리 계산·경로계획·입력 변경 인터럽트를 구현해 실측해야 한다.

## 제출 전 확인

1. `docs/charter.md`와 `docs/problem.md`의 `[작성자 이름 입력]`·`[실제 GitHub 주소 입력]`을 직접 채운다.
2. 교안의 스크린샷을 직접 추가하고 교사 검토 후 문서 상태를 갱신한다.
3. 기존 GitHub 저장소에 업로드 시 루트 폴더 구조(`docs/`, `scenes/`, `src/`, `tests/`)를 유지한다.

**참고 교안:** `팀프로젝트 1일차 팀 차터와 저장소.pdf`, `2일차 문제 정의.pdf`, `3일차 요구사항 명세.pdf`, `4일차 장면과 시스템 구조.pdf`.
