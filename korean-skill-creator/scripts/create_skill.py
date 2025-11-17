#!/usr/bin/env python3
"""
한글 클로드 스킬 생성기
사용자 요구사항을 받아 한글 기반 스킬 구조를 자동 생성합니다.
"""

import os
import sys
from pathlib import Path

def create_skill_structure(skill_name: str, output_dir: str = "."):
    """스킬 디렉토리 구조 생성"""
    skill_path = Path(output_dir) / skill_name
    
    # 디렉토리 생성
    directories = [
        skill_path,
        skill_path / "scripts",
        skill_path / "references",
        skill_path / "assets"
    ]
    
    for directory in directories:
        directory.mkdir(parents=True, exist_ok=True)
    
    return skill_path

def generate_skill_md(skill_name: str, description: str, overview: str) -> str:
    """SKILL.md 템플릿 생성"""
    template = f"""---
name: {skill_name}
description: {description}
---

# {skill_name.replace('-', ' ').title()}

## 개요 (Overview)

{overview}

## 주요 기능

[이 섹션에 스킬의 주요 기능을 간단히 나열]

## 사용 방법

### 기본 사용법

[기본적인 사용 예시]

### 고급 기능

상세한 정보는 다음 참조 문서를 확인하세요:
- **상세 가이드**: [references/detailed_guide.md](references/detailed_guide.md) - 전체 기능 및 옵션
- **예시 모음**: [references/examples.md](references/examples.md) - 실전 예시
- **API 참조**: [references/api_reference.md](references/api_reference.md) - 기술 문서 (필요시)

## 주의사항

[사용 시 주의할 점이나 제약사항]
"""
    return template

def generate_detailed_guide(skill_name: str) -> str:
    """상세 가이드 템플릿 생성"""
    template = f"""# {skill_name.replace('-', ' ').title()} - 상세 가이드

## 전체 기능 설명

### 기능 1: [기능명]

**설명**: [기능에 대한 상세 설명]

**사용법**:
```
[코드 예시]
```

**파라미터**:
- `param1`: [설명]
- `param2`: [설명]

**반환값**: [설명]

---

### 기능 2: [기능명]

**설명**: [기능에 대한 상세 설명]

**사용법**:
```
[코드 예시]
```

## 고급 설정

[고급 사용자를 위한 설정 옵션]

## 문제 해결

### 일반적인 오류

**오류**: [오류 메시지]
**원인**: [원인 설명]
**해결**: [해결 방법]

## 성능 최적화

[성능 개선을 위한 팁]
"""
    return template

def generate_examples(skill_name: str) -> str:
    """예시 모음 템플릿 생성"""
    template = f"""# {skill_name.replace('-', ' ').title()} - 예시 모음

## 예시 1: [기본 사용 예시]

**시나리오**: [어떤 상황에서 사용하는지]

**입력**:
```
[입력 예시]
```

**출력**:
```
[출력 예시]
```

**설명**: [단계별 설명]

---

## 예시 2: [중급 사용 예시]

**시나리오**: [어떤 상황에서 사용하는지]

**입력**:
```
[입력 예시]
```

**출력**:
```
[출력 예시]
```

**설명**: [단계별 설명]

---

## 예시 3: [고급 사용 예시]

**시나리오**: [어떤 상황에서 사용하는지]

**입력**:
```
[입력 예시]
```

**출력**:
```
[출력 예시]
```

**설명**: [단계별 설명]

---

## 실전 활용 케이스

### 케이스 1: [실제 프로젝트 예시]

[전체 워크플로우 설명]

### 케이스 2: [실제 프로젝트 예시]

[전체 워크플로우 설명]
"""
    return template

def generate_api_reference(skill_name: str) -> str:
    """API 참조 문서 템플릿 생성"""
    template = f"""# {skill_name.replace('-', ' ').title()} - API 참조

## 함수 목록

### function_name_1()

**설명**: [함수 설명]

**시그니처**:
```python
def function_name_1(param1: str, param2: int = 0) -> dict:
    pass
```

**파라미터**:
- `param1` (str, 필수): [설명]
- `param2` (int, 선택, 기본값: 0): [설명]

**반환값**:
- `dict`: [반환값 구조 설명]

**예외**:
- `ValueError`: [발생 조건]
- `TypeError`: [발생 조건]

**예시**:
```python
result = function_name_1("example", param2=5)
```

---

### function_name_2()

**설명**: [함수 설명]

**시그니처**:
```python
def function_name_2(data: list) -> None:
    pass
```

**파라미터**:
- `data` (list, 필수): [설명]

**반환값**:
- `None`

**예시**:
```python
function_name_2([1, 2, 3])
```

## 클래스

### ClassName

**설명**: [클래스 설명]

**속성**:
- `attribute1`: [설명]
- `attribute2`: [설명]

**메서드**:
- `method1()`: [설명]
- `method2()`: [설명]

**예시**:
```python
obj = ClassName()
obj.method1()
```

## 상수 및 설정

### CONFIG_OPTION_1

**타입**: `str`
**기본값**: `"default"`
**설명**: [설명]

### CONFIG_OPTION_2

**타입**: `int`
**기본값**: `100`
**설명**: [설명]
"""
    return template

def create_skill(skill_name: str, description: str, overview: str, output_dir: str = "."):
    """완전한 스킬 구조 생성"""
    
    # 1. 디렉토리 구조 생성
    skill_path = create_skill_structure(skill_name, output_dir)
    
    # 2. SKILL.md 생성
    skill_md_path = skill_path / "SKILL.md"
    skill_md_path.write_text(generate_skill_md(skill_name, description, overview), encoding='utf-8')
    
    # 3. references 파일들 생성
    references_path = skill_path / "references"
    
    (references_path / "detailed_guide.md").write_text(
        generate_detailed_guide(skill_name), encoding='utf-8'
    )
    
    (references_path / "examples.md").write_text(
        generate_examples(skill_name), encoding='utf-8'
    )
    
    (references_path / "api_reference.md").write_text(
        generate_api_reference(skill_name), encoding='utf-8'
    )
    
    # 4. 빈 scripts 및 assets 디렉토리는 이미 생성됨
    
    print(f"✅ 스킬 '{skill_name}' 생성 완료!")
    print(f"📂 위치: {skill_path.absolute()}")
    print(f"\n생성된 파일:")
    print(f"  - SKILL.md (개요 및 기본 사용법)")
    print(f"  - references/detailed_guide.md (상세 가이드)")
    print(f"  - references/examples.md (예시 모음)")
    print(f"  - references/api_reference.md (API 참조)")
    print(f"\n다음 단계:")
    print(f"  1. SKILL.md의 [대괄호] 부분을 실제 내용으로 채우기")
    print(f"  2. references/ 파일들을 구체적인 내용으로 업데이트")
    print(f"  3. 필요시 scripts/ 에 실행 스크립트 추가")
    print(f"  4. 필요시 assets/ 에 템플릿 파일 추가")
    
    return skill_path

if __name__ == "__main__":
    if len(sys.argv) < 4:
        print("사용법: python create_skill.py <skill-name> <description> <overview> [output-dir]")
        print('예시: python create_skill.py my-skill "간단한 설명" "개요 내용" /home/claude')
        sys.exit(1)
    
    skill_name = sys.argv[1]
    description = sys.argv[2]
    overview = sys.argv[3]
    output_dir = sys.argv[4] if len(sys.argv) > 4 else "."
    
    create_skill(skill_name, description, overview, output_dir)
