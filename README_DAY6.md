# 팀프로젝트 6일차 — 기구 설계 비교 패키지

## 먼저 읽기

이 ZIP은 기존 GitHub 저장소 전체를 대체하지 않는 **6일차 추가/갱신 파일**이다. 압축을 풀어 기존 `ceiling_display_arm` 저장소의 최상위 위치에 `docs/`, `models/`, `scripts/`, `results/` 폴더를 **병합**한다. `docs/scene.md`와 `docs/register.md`는 기존 5일차 자료를 기준으로 갱신한 파일이므로, **현재 GitHub 파일을 먼저 확인하고** 수동 수정 내용이 있다면 병합한 뒤 교체한다.

## 파일

- `docs/mechanism.md`: 관절·치수·시험 좌표·근사 검증·위험
- `docs/scene.md`: 4일차 장면 문서를 보존하면서 6일차 변경 사항 추가
- `docs/register.md`: 5일차 관리대장에 D12, D07 상태 및 6일차 기록 추가
- `models/display_arm_m_01.xml`~`m_04.xml`: MuJoCo 정적 기구 모델 4개
- `scripts/generate_models.py`: 모델 재생성
- `scripts/day6_core.py`: 화면 목표·순방향 기구학·수치 IK·단순 간섭 평가
- `scripts/run_reachability.py`: 4×5 시험 및 CSV·PNG 생성
- `scripts/check_xml_structure.py`: XML 수치·관절 구조 확인(MuJoCo 불필요)
- `scripts/check_mujoco_models.py`: MuJoCo XML 로딩 확인
- `scripts/view_pose.py`: 계산된 정지 자세를 MuJoCo Viewer에 표시
- `results/*.csv, *.png`: 여기서 실행한 SciPy 기반 **초기 근사 시험 결과**, MuJoCo 검증 아님

## Windows PowerShell (프로젝트 루트에서)

```powershell
python -m pip install numpy scipy matplotlib
python scripts/check_xml_structure.py
python scripts/run_reachability.py
python scripts/check_mujoco_models.py
python scripts/view_pose.py M-03 T-01
```

MuJoCo는 이미 사용 중인 Windows Python 설치 환경(대화에서 4.0.1 확인)에서 실행한다. `ModuleNotFoundError`가 나오면 VS Code의 Python 실행 환경을 확인한다. `view_pose.py` Viewer가 열리면 실제 눈으로 링크·스크린 위치를 확인한 뒤 직접 캡처한다.

## 범위의 한계

**현재 결과로 물리적으로 안전하거나 충돌 없이 움직일 수 있다고 판정하면 안 된다.** XML은 중력=0, 모터 없음이며 모든 목표까지의 **이동 경로**를 계산하지 않는다. 화면 뒤집힘, 링크끼리의 간섭, 가구 전체 거리, 10cm 인체 여유 등은 추후 검증한다. 일부 IK 결과는 비선형 최적화가 찾은 후보일 뿐 전역 최적해가 아니다.

## Git 반영

프로젝트 루트에서 `git status`로 확인한 뒤 `git add docs/mechanism.md docs/scene.md models scripts results README_DAY6.md`, `git commit -m "Add day 6 mechanism variants and preliminary IK check"`, `git push`로 반영한다. CSV와 PNG는 시험 근거로 함께 올리는 것을 권장한다.
