# 스킬 템플릿 구조

## 자동 생성되는 파일 구조

```
스킬-이름/
├── SKILL.md (필수)
├── scripts/ (선택)
│   └── [실행 가능한 스크립트]
├── references/ (권장)
│   ├── detailed_guide.md
│   ├── examples.md
│   ├── api_reference.md (선택)
│   └── troubleshooting.md (선택)
└── assets/ (선택)
    └── [템플릿, 이미지 등]
```

## SKILL.md 기본 템플릿

```markdown
---
name: 스킬-이름
description: 스킬 설명 및 트리거 조건. "사용자가 [행동]할 때 사용" 형식으로 명확히 작성.
---

# 스킬 제목

## 개요 (Overview)

스킬의 목적과 핵심 가치를 2-3문단으로 설명합니다.

**핵심 특징**:
- 특징 1
- 특징 2  
- 특징 3

## 주요 기능

1. **기능 1**: 간단한 설명 (1-2문장)
2. **기능 2**: 간단한 설명
3. **기능 3**: 간단한 설명

## 기본 사용법

### 사용 예시

가장 일반적인 사용 패턴:

```
[코드 또는 예시]
```

### 빠른 시작

1. 단계 1
2. 단계 2
3. 단계 3

## 상세 참조

- **전체 가이드**: [references/detailed_guide.md](references/detailed_guide.md)
- **예시 모음**: [references/examples.md](references/examples.md)
- **API 문서**: [references/api_reference.md](references/api_reference.md) (선택)
- **문제 해결**: [references/troubleshooting.md](references/troubleshooting.md)

## 주의사항

1. 주의점 1
2. 주의점 2
3. 주의점 3
```

## references/detailed_guide.md 템플릿

```markdown
# 스킬 이름 - 상세 가이드

## 기능 1: [기능명]

### 개요

기능에 대한 상세한 설명을 작성합니다.

### 사용법

**기본 형식**:
```
[사용 패턴]
```

**파라미터**:
- `param1` (타입, 필수/선택): 설명
- `param2` (타입, 필수/선택, 기본값): 설명

### 옵션

| 옵션명 | 타입 | 기본값 | 설명 |
|--------|------|--------|------|
| option1 | str | "default" | 설명 |
| option2 | int | 0 | 설명 |

### 예시

**예시 1: 기본 사용**
```
[코드]
```

**예시 2: 옵션 사용**
```
[코드]
```

### 반환값

- 성공 시: [설명]
- 실패 시: [설명]

---

## 기능 2: [기능명]

[동일한 구조 반복]

---

## 고급 설정

### 설정 1

[상세 설명]

### 설정 2

[상세 설명]

## 성능 최적화

### 팁 1

[설명]

### 팁 2

[설명]
```

## references/examples.md 템플릿

```markdown
# 스킬 이름 - 예시 모음

## 기본 예시

### 예시 1: [제목]

**시나리오**: 어떤 상황에서 이 예시를 사용하는지 설명

**입력**:
```
[입력 데이터 또는 코드]
```

**출력**:
```
[결과]
```

**단계별 설명**:
1. 단계 1 설명
2. 단계 2 설명
3. 단계 3 설명

---

### 예시 2: [제목]

[동일한 구조]

---

## 중급 예시

### 예시 3: [제목]

**시나리오**: [설명]

**요구사항**:
- 요구사항 1
- 요구사항 2

**구현**:
```
[코드]
```

**결과**:
```
[출력]
```

**핵심 포인트**:
- 포인트 1
- 포인트 2

---

## 고급 예시

### 예시 4: [복잡한 사용 케이스]

**시나리오**: [실전 상황 설명]

**전체 워크플로우**:
1. 준비 단계
2. 실행 단계
3. 후처리 단계

**코드**:
```
[전체 코드]
```

**주의사항**:
- 주의점 1
- 주의점 2

---

## 실전 케이스 스터디

### 케이스 1: [실제 프로젝트 예시]

**배경**: [프로젝트 배경 설명]

**목표**: [달성하고자 하는 목표]

**적용 방법**:
```
[구체적인 적용 코드]
```

**결과**: [실제 성과]

**배운 점**: [인사이트]
```

## references/api_reference.md 템플릿 (선택)

```markdown
# 스킬 이름 - API 참조

## 함수 목록

### function_name_1()

**설명**: 함수가 무엇을 하는지 설명

**시그니처**:
```python
def function_name_1(param1: str, param2: int = 0) -> dict:
    """함수 독스트링"""
    pass
```

**파라미터**:
- `param1` (str, 필수): 파라미터 설명
- `param2` (int, 선택, 기본값: 0): 파라미터 설명

**반환값**:
- `dict`: 반환되는 딕셔너리 구조 설명
  ```python
  {
      "key1": "value",
      "key2": 123
  }
  ```

**예외**:
- `ValueError`: 발생 조건
- `TypeError`: 발생 조건

**사용 예시**:
```python
result = function_name_1("example", param2=5)
print(result)
```

---

### function_name_2()

[동일한 구조]

---

## 클래스

### ClassName

**설명**: 클래스 목적 설명

**생성자**:
```python
def __init__(self, arg1: str, arg2: int = 10):
    pass
```

**속성**:
- `attribute1` (str): 속성 설명
- `attribute2` (int): 속성 설명

**메서드**:

#### method1()

**설명**: 메서드 설명

**시그니처**:
```python
def method1(self, param: str) -> None:
    pass
```

**예시**:
```python
obj = ClassName("test")
obj.method1("example")
```

---

## 상수 및 설정

### CONSTANT_NAME

**타입**: `str`  
**값**: `"constant_value"`  
**설명**: 상수 설명

---

## 타입 정의

### CustomType

**설명**: 커스텀 타입 설명

**구조**:
```python
from typing import TypedDict

class CustomType(TypedDict):
    field1: str
    field2: int
    field3: list[str]
```

**사용 예시**:
```python
data: CustomType = {
    "field1": "value",
    "field2": 42,
    "field3": ["a", "b"]
}
```
```

## references/troubleshooting.md 템플릿 (선택)

```markdown
# 스킬 이름 - 문제 해결

## 일반적인 오류

### 오류 1: [오류 메시지 또는 증상]

**증상**:
```
[오류 메시지 또는 증상 설명]
```

**원인**:
- 원인 1
- 원인 2

**해결 방법**:
1. 해결 단계 1
2. 해결 단계 2
3. 해결 단계 3

**예방**:
- 예방 방법

---

### 오류 2: [제목]

[동일한 구조]

---

## FAQ

### Q: [자주 묻는 질문 1]

A: [답변]

**예시**:
```
[예시 코드 또는 설명]
```

---

### Q: [자주 묻는 질문 2]

A: [답변]

---

## 성능 이슈

### 이슈 1: [제목]

**증상**: [설명]

**원인**: [원인 분석]

**최적화 방법**:
```
[최적화 코드]
```

---

## 호환성 이슈

### Python 버전

- Python 3.8+: 완전 지원
- Python 3.7: 제한적 지원 (제약사항: ...)
- Python 3.6 이하: 미지원

### 운영체제

- Linux: 완전 지원
- macOS: 완전 지원
- Windows: [특이사항]

---

## 디버깅 팁

### 팁 1: [제목]

[상세 설명]

### 팁 2: [제목]

[상세 설명]

---

## 추가 도움

문제가 해결되지 않으면:
1. [GitHub Issues 링크]
2. [커뮤니티 포럼 링크]
3. [문의 이메일]
```

## 파일별 목적 요약

| 파일 | 목적 | 필수 여부 |
|------|------|-----------|
| SKILL.md | 개요 및 기본 사용법 | 필수 |
| detailed_guide.md | 전체 기능 상세 설명 | 권장 |
| examples.md | 난이도별 예시 모음 | 권장 |
| api_reference.md | 기술 문서 (함수/클래스) | 선택 |
| troubleshooting.md | 문제 해결 가이드 | 선택 |
