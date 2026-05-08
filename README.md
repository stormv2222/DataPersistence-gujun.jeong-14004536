# DataPersistence — JSON 파일 기반 CRUD 콘솔 애플리케이션

외부 라이브러리 없이 직접 구현한 JSON 파서(`json_lib`)를 데이터 저장소로 사용하는 콘솔 CRUD 애플리케이션입니다.

---

## 프로젝트 구조

```
├── json_lib/           # 자체 구현 JSON 라이브러리
│   ├── __init__.py     # 공개 API: load(), dump()
│   ├── lexer.py        # 문자열 → 토큰 스트림
│   ├── parser.py       # 토큰 스트림 → Python 객체
│   └── serializer.py   # Python 객체 → JSON 문자열
├── app/                # 애플리케이션
│   ├── repository.py   # JSON 파일 기반 데이터 CRUD
│   └── console.py      # 콘솔 UI (메뉴 입출력)
├── tests/              # 전체 테스트 (129개)
├── docs/
│   └── SPEC.md         # 기능 요구사항
├── run.py              # 앱 실행 진입점
└── sample.json         # json_lib 동작 확인용 샘플
```

---

## 주요 기능

| 기능 | 설명 |
|------|------|
| **Create** | 필드명·값을 자유롭게 입력해 레코드 추가 |
| **Read** | 전체 목록 조회 / ID로 단건 조회 |
| **Search** | 키-값 조건으로 레코드 검색 |
| **Update** | 기존 레코드의 특정 필드 수정 |
| **Delete** | 확인 절차(y/n) 후 안전하게 삭제 |

데이터는 JSON 파일(`data.json`)에 저장되며, Python 표준 `json` 모듈 대신 `json_lib`를 사용합니다.

---

## 실행 방법

```bash
# 가상환경 생성 및 활성화
python -m venv .venv
.venv\Scripts\activate      # Windows
# source .venv/bin/activate  # macOS/Linux

# 의존 패키지 설치 (pytest만 필요)
pip install pytest

# 앱 실행
python run.py
```

---

## 테스트

```bash
# 전체 테스트 실행
.venv/Scripts/python -m pytest tests/ -v
```

총 **129개** 테스트가 전부 통과합니다.

| 테스트 파일 | 대상 |
|-------------|------|
| `test_lexer.py` | 토크나이저 |
| `test_parser.py` | 파서 |
| `test_serializer.py` | 직렬화기 |
| `test_integration.py` | json_lib load/dump 통합 |
| `test_repository.py` | CRUD 저장소 |
| `test_console.py` | 콘솔 UI |
| `test_regression.py` | SPEC.md 요구사항 회귀 |

---

## json_lib 개요

표준 `json` 모듈 없이 직접 구현한 JSON 라이브러리입니다.

```python
import json_lib

# 파일에서 읽기
data = json_lib.load('data.json')

# 파일에 쓰기 (indent 옵션으로 pretty print)
json_lib.dump(data, 'data.json', indent=2)
```

- **Lexer**: 입력 문자열을 토큰 스트림으로 변환
- **Parser**: 토큰 스트림을 Python 객체(`dict`, `list`, `str`, `int`, `float`, `bool`, `None`)로 변환
- **Serializer**: Python 객체를 JSON 문자열로 직렬화 (들여쓰기 지원)

---

## 개발 방식

- **TDD**: 테스트 먼저 작성 후 구현 (Red → Green)
- **Phase 단위 진행**: 각 단계가 독립적으로 동작하는 상태를 유지
- **회귀 검증**: 각 Phase 완료 시 전체 테스트 스위트 통과 확인
