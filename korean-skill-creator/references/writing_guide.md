# 한글 스킬 작성 가이드

## 문서 작성 원칙

### 1. Progressive Disclosure 필수

**규칙**: SKILL.md가 길어지면 반드시 별도 파일로 분리하세요.

```
❌ 잘못된 예:
SKILL.md (1000줄)
└── 모든 내용이 한 파일에

✅ 올바른 예:
SKILL.md (100줄)
├── 개요
├── 기본 사용법
└── 참조 링크 → references/

references/
├── detailed_guide.md (상세 설명)
├── examples.md (예시)
└── api_reference.md (API 문서)
```

### 2. SKILL.md 작성 규칙

**목표**: 500줄 이하 유지

**포함할 내용**:
- 개요 (2-3문단)
- 핵심 기능 요약
- 가장 일반적인 사용 예시 1-2개
- references/ 파일 링크

**제외할 내용**:
- 상세한 파라미터 설명 → `detailed_guide.md`
- 다양한 예시 → `examples.md`
- API 문서 → `api_reference.md`
- 문제 해결 → `troubleshooting.md`

### 3. 한글 문서 작성 스타일

#### 명료성
```
❌ 나쁜 예: "해당 기능을 사용하면 됩니다"
✅ 좋은 예: "rotate_image() 함수를 사용하세요"
```

#### 예시 중심
```
❌ 나쁜 예: "이 함수는 이미지를 회전시킵니다"
✅ 좋은 예:
rotate_image("photo.jpg", 90)  # 90도 회전
```

#### 계층적 구조
```
1. 개요 (무엇을?)
2. 기본 사용 (어떻게?)
3. 상세 참조 (더 알고 싶다면?)
```

## SKILL.md 템플릿

```markdown
---
name: skill-name
description: [트리거 조건을 포함한 명확한 설명]
---

# 스킬 이름

## 개요 (Overview)

[2-3문단으로 스킬의 목적과 핵심 가치 설명]

## 주요 기능

1. **기능 1**: 간단한 설명
2. **기능 2**: 간단한 설명
3. **기능 3**: 간단한 설명

## 기본 사용법

가장 일반적인 사용 예시:

[코드 또는 예시]

## 상세 참조

- **전체 기능**: [references/detailed_guide.md](references/detailed_guide.md)
- **예시 모음**: [references/examples.md](references/examples.md)
- **문제 해결**: [references/troubleshooting.md](references/troubleshooting.md)

## 주의사항

[중요한 제약사항이나 주의점]
```

## references/ 파일 작성

### detailed_guide.md

**목적**: 모든 기능의 상세 설명

**구조**:
```markdown
# 스킬 이름 - 상세 가이드

## 기능 1: [이름]

### 개요
[기능 설명]

### 사용법
[상세 사용법]

### 파라미터
- param1: 설명
- param2: 설명

### 예시
[코드 예시]

---

## 기능 2: [이름]
...
```

### examples.md

**목적**: 난이도별 실전 예시 제공

**구조**:
```markdown
# 스킬 이름 - 예시 모음

## 기본 예시

### 예시 1: [제목]
**시나리오**: [상황 설명]
**코드**:
```python
[코드]
```
**결과**: [결과 설명]

## 중급 예시
...

## 고급 예시
...

## 실전 케이스
...
```

### api_reference.md (선택)

**목적**: 기술 문서 (함수, 클래스)

**구조**:
```markdown
# 스킬 이름 - API 참조

## 함수

### function_name()

**시그니처**:
```python
def function_name(param1: str) -> dict:
```

**파라미터**:
- param1 (str): 설명

**반환값**:
- dict: 설명

**예외**:
- ValueError: 발생 조건

**예시**:
```python
result = function_name("test")
```
```

### troubleshooting.md

**목적**: 문제 해결 가이드

**구조**:
```markdown
# 스킬 이름 - 문제 해결

## 일반적인 오류

### 오류 1: [오류 메시지]
**원인**: [설명]
**해결**: [해결 방법]

### 오류 2: [오류 메시지]
...

## FAQ

### Q: [질문]
A: [답변]
```

## 파일 분리 기준

### SKILL.md가 500줄을 넘으면

**분리 대상**:
1. 상세 파라미터 설명 → `detailed_guide.md`
2. 다수의 예시 → `examples.md`
3. API 문서 → `api_reference.md`
4. 문제 해결 → `troubleshooting.md`
5. 특정 도메인 지식 → `domain_specific.md`

**분리 방법**:
```markdown
// SKILL.md에서
## 고급 기능

상세한 내용은 [references/advanced.md](references/advanced.md)를 참조하세요.

// references/advanced.md 생성
# 고급 기능 가이드
[상세 내용]
```

## 체크리스트

스킬 작성 완료 전 확인사항:

- [ ] SKILL.md는 500줄 이하인가?
- [ ] 모든 문서가 UTF-8 인코딩인가?
- [ ] description에 트리거 조건이 명확한가?
- [ ] references/ 파일이 SKILL.md에서 링크되어 있는가?
- [ ] 각 기능에 예시가 포함되어 있는가?
- [ ] 스킬 이름이 kebab-case인가?
- [ ] 한글 문서가 명료하고 간결한가?
