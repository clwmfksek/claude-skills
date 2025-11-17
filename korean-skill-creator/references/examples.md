# 한글 스킬 생성기 - 실전 예시

## 예시 1: 코드 변경사항 시각화 스킬

### 사용자 요청

"AI가 코드 변경사항을 기록해서 그걸 시각적으로 보여주는 로컬 사이트를 만드는 클로드 스킬 만들어줘"

### 1단계: 요구사항 수집

**질문과 답변**:

**Q**: 스킬 이름을 어떻게 지을까요? (kebab-case로)  
**A**: code-change-visualizer

**Q**: 스킬이 어떤 기능을 제공해야 할까요?  
**A**:
1. Git diff 분석
2. 변경사항을 HTML로 시각화
3. 로컬 웹 서버 실행
4. 변경 히스토리 추적

**Q**: 구체적인 사용 시나리오를 알려주세요  
**A**:
- "최근 커밋의 변경사항을 보여줘"
- "지난 주 작업 내용을 시각화해줘"
- "특정 파일의 변경 히스토리를 보고 싶어"

**Q**: 어떤 리소스가 필요할까요?  
**A**:
- scripts: Git 분석 스크립트, 웹 서버 스크립트
- assets: HTML/CSS/JS 템플릿

### 2단계: 스킬 구조 생성

```bash
python scripts/create_skill.py code-change-visualizer \
  "Git 코드 변경사항을 시각적으로 분석하고 로컬 웹으로 표시하는 도구" \
  "Git 저장소의 변경사항을 diff 분석하여 HTML로 시각화하고, 로컬 웹 서버로 표시합니다." \
  /home/claude
```

생성된 구조:
```
code-change-visualizer/
├── SKILL.md
├── scripts/
├── references/
│   ├── detailed_guide.md
│   ├── examples.md
│   └── api_reference.md
└── assets/
```

### 3단계: SKILL.md 작성

```markdown
---
name: code-change-visualizer
description: Git 코드 변경사항을 시각적으로 분석하고 로컬 웹으로 표시. 사용자가 "코드 변경사항 보여줘", "커밋 히스토리 시각화" 등을 요청할 때 사용. Git diff를 분석하여 HTML로 시각화하고 로컬 서버로 표시.
---

# 코드 변경사항 시각화 도구

## 개요 (Overview)

Git 저장소의 코드 변경사항을 자동으로 분석하여 시각적으로 표시하는 도구입니다. 
diff 분석, HTML 생성, 로컬 웹 서버 실행까지 원스톱으로 처리합니다.

**핵심 특징**:
- Git diff 자동 분석
- 컬러풀한 HTML 시각화
- 로컬 웹 서버 내장
- 변경 히스토리 추적

## 주요 기능

1. **Diff 분석**: Git diff를 파싱하여 변경사항 추출
2. **시각화**: HTML/CSS/JS로 변경사항을 보기 좋게 표시
3. **웹 서버**: 로컬 서버로 결과를 바로 확인
4. **히스토리**: 시간순 변경 히스토리 제공

## 기본 사용법

```bash
# 최근 커밋 시각화
python scripts/visualize.py

# 특정 커밋 범위
python scripts/visualize.py --from HEAD~5 --to HEAD

# 웹 서버 실행 (기본 포트 8080)
python scripts/serve.py
```

브라우저에서 `http://localhost:8080` 접속

## 상세 참조

- **전체 기능**: [references/detailed_guide.md](references/detailed_guide.md)
- **사용 예시**: [references/examples.md](references/examples.md)
- **API 문서**: [references/api_reference.md](references/api_reference.md)

## 주의사항

1. Git 저장소 내에서만 작동
2. Python 3.8+ 필요
3. git 명령어 필수
```

### 4단계: scripts 추가

**scripts/visualize.py** (Git diff 분석):
```python
#!/usr/bin/env python3
import subprocess
import json
from pathlib import Path

def analyze_diff(from_commit="HEAD~1", to_commit="HEAD"):
    """Git diff 분석"""
    cmd = ["git", "diff", from_commit, to_commit, "--stat"]
    result = subprocess.run(cmd, capture_output=True, text=True)
    
    return {
        "from": from_commit,
        "to": to_commit,
        "diff": result.stdout
    }

def generate_html(diff_data):
    """HTML 생성"""
    template = Path("assets/template.html").read_text()
    # ... HTML 생성 로직
    return html

if __name__ == "__main__":
    data = analyze_diff()
    html = generate_html(data)
    Path("output/index.html").write_text(html)
```

**scripts/serve.py** (웹 서버):
```python
#!/usr/bin/env python3
import http.server
import socketserver

PORT = 8080

Handler = http.server.SimpleHTTPRequestHandler
Handler.directory = "output"

with socketserver.TCPServer(("", PORT), Handler) as httpd:
    print(f"Server running at http://localhost:{PORT}")
    httpd.serve_forever()
```

### 5단계: assets 추가

**assets/template.html**:
```html
<!DOCTYPE html>
<html>
<head>
    <title>Code Changes</title>
    <style>
        .added { background: #e6ffed; }
        .removed { background: #ffeef0; }
        /* ... 스타일 */
    </style>
</head>
<body>
    <h1>Code Changes: {{from}} → {{to}}</h1>
    <div id="diff-container">
        {{diff_content}}
    </div>
</body>
</html>
```

### 6단계: Claude Code에서 사용

**디렉토리 배치**:
```bash
# Claude Code 스킬 디렉토리로 이동
mv code-change-visualizer ~/.claude/skills/

# 또는 심볼릭 링크 생성
ln -s /path/to/code-change-visualizer ~/.claude/skills/
```

**사용**:
이제 Claude Code에서 "코드 변경사항 보여줘"라고 요청하면 자동으로 이 스킬이 활성화됩니다.

### 완성된 스킬 구조

```
code-change-visualizer/
├── SKILL.md (200줄)
├── scripts/
│   ├── visualize.py (Git diff 분석)
│   └── serve.py (웹 서버)
├── references/
│   ├── detailed_guide.md (모든 옵션 설명)
│   ├── examples.md (실전 예시)
│   └── api_reference.md (Python API 문서)
└── assets/
    ├── template.html (HTML 템플릿)
    ├── style.css (스타일시트)
    └── script.js (JavaScript)
```

---

## 예시 2: 회사 문서 템플릿 스킬

### 사용자 요청

"우리 회사 공식 문서 템플릿으로 보고서를 자동 생성하는 스킬 만들어줘"

### 1단계: 요구사항 수집

**Q**: 어떤 종류의 문서를 생성하나요?  
**A**: 
- 주간 보고서
- 프로젝트 제안서
- 회의록

**Q**: 템플릿에 필수 요소가 있나요?  
**A**:
- 회사 로고
- 표준 폰트 (나눔고딕)
- 고정 레이아웃
- 승인자 서명란

### 2단계: 스킬 구조 생성

```bash
python scripts/create_skill.py company-doc-templates \
  "회사 공식 문서 템플릿으로 보고서 자동 생성" \
  "회사의 공식 문서 형식을 따르는 보고서, 제안서, 회의록을 자동 생성합니다." \
  /home/claude
```

### 3단계: assets 준비

```
assets/
├── templates/
│   ├── weekly_report.docx (주간 보고서 템플릿)
│   ├── proposal.docx (제안서 템플릿)
│   └── meeting_notes.docx (회의록 템플릿)
├── images/
│   └── company_logo.png
└── fonts/
    └── NanumGothic.ttf
```

### 4단계: SKILL.md 작성

```markdown
---
name: company-doc-templates
description: 회사 공식 문서 템플릿 자동 생성 도구. "주간 보고서 만들어줘", "제안서 작성" 등 회사 공식 문서 생성 요청 시 사용. 템플릿 기반으로 일관된 형식의 문서 생성.
---

# 회사 문서 템플릿 생성기

## 개요

회사의 공식 문서 형식을 자동으로 적용하여 보고서, 제안서, 회의록을 생성합니다.

**지원 문서**:
- 주간 보고서
- 프로젝트 제안서
- 회의록

## 기본 사용법

```python
from scripts import generate_doc

# 주간 보고서 생성
generate_doc.create_weekly_report({
    "week": "2024-01-15",
    "highlights": ["항목1", "항목2"],
    "next_steps": ["계획1", "계획2"]
})
```

## 상세 참조

- **템플릿 가이드**: [references/template_guide.md](references/template_guide.md)
- **예시**: [references/examples.md](references/examples.md)
```

---

## 예시 3: API 문서 자동 생성 스킬

### 요구사항

"FastAPI 코드에서 자동으로 한글 API 문서를 생성하는 스킬"

### 생성 과정

1. **스킬 이름**: `fastapi-doc-generator`
2. **핵심 기능**:
   - FastAPI 코드 파싱
   - 엔드포인트 추출
   - 한글 문서 생성
   - Markdown/HTML 출력

3. **scripts**:
   - `parse_fastapi.py`: FastAPI 코드 분석
   - `generate_docs.py`: 문서 생성

4. **assets**:
   - `doc_template.md`: Markdown 템플릿
   - `api_template.html`: HTML 템플릿

### SKILL.md (간결 버전)

```markdown
---
name: fastapi-doc-generator  
description: FastAPI 코드에서 한글 API 문서 자동 생성. "API 문서 만들어줘", "엔드포인트 문서화" 요청 시 사용.
---

# FastAPI 문서 생성기

## 개요

FastAPI 코드를 분석하여 자동으로 한글 API 문서를 생성합니다.

## 기본 사용

```bash
python scripts/generate_docs.py app.py --output docs/
```

## 상세 참조

- **사용 가이드**: [references/usage_guide.md](references/usage_guide.md)
- **커스터마이징**: [references/customization.md](references/customization.md)
```

---

## 공통 패턴

모든 예시에서 확인할 수 있는 공통 패턴:

### 1. SKILL.md는 간결하게
- 개요 2-3문단
- 기본 사용법 1-2개
- 참조 링크

### 2. 상세 내용은 references로
- detailed_guide.md: 모든 옵션
- examples.md: 다양한 예시
- api_reference.md: 기술 문서

### 3. 실행 가능한 코드는 scripts에
- 재사용 가능한 Python/Bash 스크립트
- 테스트 완료된 코드

### 4. 템플릿은 assets에
- DOCX, HTML 템플릿
- 이미지, 폰트 등 리소스

이 패턴을 따르면 Progressive Disclosure 원칙을 준수하면서 일관성 있는 스킬을 만들 수 있습니다.
