# 산출물 관리대장 — 천장형 디스플레이 로봇팔

> 책임: 프로젝트 담당자(1인) · 자체 검토 및 교사 검토 예정 · v1.4 (6일차 기구 설계 초안 반영)

| ID | 산출물 | 단계/차시 | 작성 | 검토 | 상태 | 버전 | 경로 |
|---|---|---|---|---|---|---|---|
| D01 | 문제 정의서 | Discovery/2 | 본인(PM) | 본인·교사 예정 | 검토 전 | v2.2 | `docs/problem.md` |
| D02 | 팀 차터 | Discovery/1 | 본인(PM) | 본인·교사 예정 | 검토 전 | v1.2 | `docs/charter.md` |
| D03 | 요구사항 명세 | Requirements/3 | 본인(PM) | 본인(QA)·교사 예정 | 작성 | v1.0 | `docs/requirements.md` |
| D04 | 요구사항 추적표 | Requirements/후속 | 본인(QA) | 본인 | 예정 | — | 작성 예정 |
| D05 | 일정·위험 | Requirements/후속 | 본인(PM) | 본인 | 예정 | — | 작성 예정 |
| D06 | 시스템 구조·ICD | Design/4 | 본인(설계) | 본인(개발) | 초안(ROS 2 적용 검토 필요) | v1.0 | `docs/architecture.md` |
| D07 | 장면 구성표·v0 및 6일차 확장 | Design/4~6 | 본인(설계) | 본인(PM) | 확장 초안(MuJoCo 실기동 검증 대기) | v1.1 | `docs/scene.md`, `scenes/display_arm.xml` |
| D08 | 안전 개념 | Design/4 | 본인(설계) | 본인(QA) | 초안 | v1.0 | `docs/architecture.md` |
| D09 | 기능 분해서 | Design/5 | 본인(설계) | 본인(QA)·교사 예정 | 작성 | v0.1 | `docs/functions.md` |
| D10 | 개념 설계서 | Design/5 | 본인(설계) | 본인(QA)·교사 예정 | 작성 | v0.1 | `docs/concept.md` |
| D11 | 개발 환경 명세 | Design/5 | 본인(개발) | 본인(QA)·교사 예정 | 작성(버전 확인 대기) | v0.1 | `docs/env.md` |

| D12 | 기구 설계서·도달성 예비 검증 | Design/6 | 본인(설계) | 본인(QA)·교사 예정 | 초안(SciPy IK 수행, MuJoCo 실기동 검증 대기) | v0.1 | `docs/mechanism.md`, `models/`, `results/` |

## 상태와 후속 작업

- 4일차 D06~D08은 후속 설계에서 갱신할 **초안**으로 관리한다.
- 5일차 D09~D11은 문서 초안 작성 상태이며, 교사 승인 또는 시스템 구현 완료를 뜻하지 않는다.
- D03의 R-10에 천장 보관 기능(Should)이 이미 포함되어 있으므로 새 요구사항 ID를 만들지 않는다.
- ROS 2는 필수 요구사항이 아니라 학습 기술을 활용하기 위한 **도입 계획**이다. 4일차 인터페이스 문서는 실제 연동 방식을 정할 때 갱신한다.
- MuJoCo 실행 화면 캡처는 실제 사용자가 촬영한 파일로 저장·업로드한다. 기존 프로젝트의 경로 안내와 비교하여 스크린샷 위치를 통일한다.

## 기존 관련 코드

`src/judge.py`, `tests/test_judge.py`, `src/target_pose.py`, `tests/test_target_pose.py`, `src/check_scene.py`, `src/view_scene.py`.

- **6일차**: 4가지 링크/기울기 대안의 기구학 계산 결과를 기록했으며, MuJoCo 실행 및 최종 선택은 미완료이다.
