# 한글 스킬 생성기 - 문제 해결

## 일반적인 오류

### 오류 1: "SKILL.md가 너무 길어요"

**증상**:
- SKILL.md 파일이 500줄을 초과
- 너무 많은 정보가 한 파일에 집중

**원인**:
- Progressive disclosure 원칙 미적용
- 상세 내용을 SKILL.md에 직접 작성

**해결 방법**:
1. SKILL.md에서 상세 설명 부분을 찾기
2. references/ 폴더에 새 파일 생성 (예: detailed_xxx.md)
3. 해당 내용을 새 파일로 이동
4. SKILL.md에 링크만 남기기:
   ```markdown
   상세한 내용은 [references/detailed_xxx.md](references/detailed_xxx.md)를 참조하세요.
   ```

**예방**:
- SKILL.md 작성 시 처음부터 간결하게 유지
- 상세 설명은 바로 references/로 작성

---

### 오류 2: "스킬이 트리거되지 않아요"

**증상**:
- 사용자가 요청해도 스킬이 활성화되지 않음

**원인**:
- description에 트리거 조건이 불명확
- 너무 일반적인 설명

**해결 방법**:

❌ 나쁜 예:
```yaml
description: 문서를 만드는 스킬
```

✅ 좋은 예:
```yaml
description: 회사 공식 문서 템플릿 생성 도구. "주간 보고서 만들어줘", "제안서 작성" 등 회사 공식 문서 생성 요청 시 사용. 템플릿 기반으로 일관된 형식의 문서 생성.
```

**핵심**:
1. 무엇을 하는 스킬인지 명확히
2. 언제 사용하는지 구체적으로 (예시 포함)
3. 주요 기능 간략히 언급

---

### 오류 3: "스킬이 인식되지 않아요"

**증상**:
- Claude Code에서 스킬을 찾을 수 없음

**원인**:
- 스킬이 올바른 위치에 없음
- SKILL.md 파일이 없음

**해결 방법**:

1. 스킬 위치 확인:
```bash
# Claude Code 스킬 디렉토리
ls ~/.claude/skills/

# 또는 프로젝트 로컬 스킬
ls ./.claude/skills/
```

2. 스킬 구조 확인:
```
my-skill/
├── SKILL.md     ← 필수!
├── scripts/
├── references/
└── assets/
```

3. SKILL.md frontmatter 확인:
```yaml
---
name: my-skill
description: ...
---
```

---

### 오류 4: "한글이 깨져요"

**증상**:
- 생성된 파일의 한글이 깨짐

**원인**:
- UTF-8 인코딩 미사용

**해결 방법**:

Python에서 파일 작성 시:
```python
# ❌ 잘못된 방법
with open("file.md", "w") as f:
    f.write(content)

# ✅ 올바른 방법
with open("file.md", "w", encoding="utf-8") as f:
    f.write(content)

# 또는
Path("file.md").write_text(content, encoding="utf-8")
```

---

### 오류 5: "스크립트가 실행되지 않아요"

**증상**:
```
Permission denied: ./scripts/my_script.py
```

**원인**:
- 실행 권한 미부여

**해결 방법**:

```bash
# 실행 권한 부여
chmod +x scripts/my_script.py

# 또는 python으로 직접 실행
python scripts/my_script.py
```

스크립트 첫 줄에 shebang 추가:
```python
#!/usr/bin/env python3
```

---

## FAQ

### Q: SKILL.md와 references/ 파일의 차이는?

A: 
- **SKILL.md**: 개요 및 기본 사용법만 (500줄 이하)
- **references/**: 상세 설명, 예시, API 문서 등 (제한 없음)

Claude는 먼저 SKILL.md를 읽고, 필요하면 references/ 파일을 추가로 읽습니다.

---

### Q: 모든 스킬에 references/가 필요한가요?

A: 아니요. 간단한 스킬은 SKILL.md만으로도 충분합니다. 하지만 대부분의 경우 references/를 사용하면 더 체계적입니다.

**판단 기준**:
- SKILL.md가 300줄 이하면 → references/ 불필요할 수 있음
- SKILL.md가 300줄 초과하면 → references/ 필수

---

### Q: scripts와 assets의 차이는?

A:
- **scripts/**: Claude가 **실행**하는 코드 (Python, Bash 등)
- **assets/**: Claude가 **복사**하거나 **참조**하는 파일 (템플릿, 이미지 등)

**예시**:
```
scripts/
└── generate_doc.py  ← 실행하는 스크립트

assets/
└── template.docx    ← 복사해서 사용하는 템플릿
```

---

### Q: 스킬 이름 규칙은?

A: 
- **형식**: kebab-case (소문자 + 하이픈)
- **예시**: `code-analyzer`, `doc-generator`, `api-helper`
- **금지**: camelCase, snake_case, 공백, 특수문자

```
✅ 올바른 예: my-skill-name
❌ 잘못된 예: mySkillName, my_skill_name, My Skill
```

---

### Q: 여러 스킬을 하나로 합칠 수 있나요?

A: 가능하지만 권장하지 않습니다.

**이유**:
1. 스킬은 단일 책임 원칙 적용
2. 명확한 트리거 조건 유지
3. 관리 및 업데이트 용이성

**대신**:
- 비슷한 기능이라도 별도 스킬로 분리
- 필요시 서로 참조하도록 구성

---

### Q: 스킬을 업데이트하려면?

A:
1. 스킬 폴더에서 파일 수정
2. 테스트
3. Claude Code가 자동으로 변경사항 감지
   - 또는 Claude Code 재시작

**디렉토리 형태**이므로 별도 패키징 불필요합니다.

---

### Q: 스킬 테스트 방법은?

A:
1. **문서 테스트**: 직접 읽어보며 명확성 확인
2. **스크립트 테스트**: scripts/의 모든 코드 실행해보기
3. **통합 테스트**: Claude Code에 배치하고 실제 사용 시나리오로 테스트
4. **YAML 검증**: SKILL.md의 frontmatter 문법 확인

**로컬 테스트**:
```bash
# 스킬 디렉토리로 이동
cd my-skill

# SKILL.md 확인
cat SKILL.md

# 스크립트 테스트
python scripts/my_script.py
```

---

## 성능 최적화

### 팁 1: SKILL.md 토큰 절약

SKILL.md는 항상 로드되므로 최대한 간결하게:

❌ 비효율적:
```markdown
## 기능 1

이 기능은 매우 유용한 기능으로, 사용자가 다양한 상황에서 활용할 수 있습니다.
특히 다음과 같은 경우에 효과적입니다...
(100줄 계속)
```

✅ 효율적:
```markdown
## 기능 1

간단한 설명 (2-3문장)

상세 내용: [references/feature1.md](references/feature1.md)
```

---

### 팁 2: 스크립트 최적화

스크립트는 실행만 되고 컨텍스트에 로드되지 않을 수 있으므로:
- 복잡한 로직은 스크립트로
- 간단한 로직만 SKILL.md에 예시로

---

### 팁 3: 파일 분리 전략

```
100줄 이하: SKILL.md에 직접 작성
100-300줄: 고려 (선택적 분리)
300줄 이상: 반드시 references/로 분리
```

---

## 추가 도움

### 참고 자료

- **공식 스킬 예시**: `/mnt/skills/public/` 및 `/mnt/skills/examples/`
- **작성 가이드**: [references/writing_guide.md](references/writing_guide.md)
- **템플릿 구조**: [references/template_structure.md](references/template_structure.md)

### 문의

문제가 계속되면 다음을 확인하세요:
1. 기존 스킬 예시 참조
2. 작성 가이드 재확인
3. package_skill.py의 에러 메시지 주의 깊게 읽기
