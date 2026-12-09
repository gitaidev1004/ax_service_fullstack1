# AX 서비스 풀스택 빌더 — VOL.1 소스 코드

교재 "VOL.1 AX 프로덕트 기획 & 서비스 설계" 본문에 실린
모든 코드 파일과 문서 템플릿을 교재와 동일한 경로로 담았습니다.

## 실행 환경
- Windows 10 / Windows 11 (64비트)
- Python 3.13.x
- Visual Studio Code (Python 확장 설치)

## 처음 한 번만 하는 준비
```
d:
cd ax_vol1
python -m venv pydev
pydev\Scripts\activate
```
프롬프트 앞에 (pydev) 가 표시되면 준비가 끝난 것입니다.

## 실행 방법
각 코드는 해당 장 폴더에서 실행합니다.

```
(pydev) D:\ax_vol1\ch01> python 01_environment/hello_ax.py
(pydev) D:\ax_vol1\ch02> python 01_analysis/survey_summary.py
(pydev) D:\ax_vol1\ch03> python 01_req/req_check.py
(pydev) D:\ax_vol1\ch04> python 02_style/contrast_check.py
(pydev) D:\ax_vol1\ch05> python 04_prototype/html_check.py
(pydev) D:\ax_vol1\ch06> python setup_project.py
```

HTML 프로토타입은 브라우저로 엽니다.
```
(pydev) D:\ax_vol1\ch05> start 04_prototype/dashboard.html
```

## 폴더 구성
| 경로 | 내용 | 교재 위치 |
|------|------|-----------|
| ch01/ | 개발 환경 확인, 첫 프로그램 | 1장 |
| ch02/ | 설문 집계, 경쟁 분석, 비용 계산 | 2장 |
| ch03/ | 요구사항 점검, 추적 점검 | 3장 |
| ch04/ | 색상 대비 검사 | 4장 |
| ch05/ | HTML/CSS 프로토타입, 점검 | 5장 |
| ch06/ | 프로젝트 폴더 생성, 산출물 점검 | 6장 |
| docs/ | 기획·설계 문서 템플릿 | 2~5장 |
| prompts/ | AI 프롬프트 규칙 | 5장 |

## 주의
- 코드는 모두 가상환경을 활성화한 상태에서 실행하세요.
- 외부 라이브러리 설치가 필요한 코드는 없습니다(표준 라이브러리만 사용).
- 문서 파일(.md)은 내용을 자신의 프로젝트에 맞게 수정해 사용하세요.
