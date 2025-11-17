# 한글 클로드 스킬 생성기

Claude Code용 한글 스킬을 자동으로 생성하는 도구입니다.

## 🚀 빠른 시작

### 1. 스킬 설치

이 디렉토리를 Claude Code의 스킬 폴더에 배치하세요:

```bash
# 방법 1: 복사
cp -r korean-skill-creator ~/.claude/skills/

# 방법 2: 심볼릭 링크
ln -s /path/to/korean-skill-creator ~/.claude/skills/
```

### 2. 스킬 사용

Claude Code에서 다음과 같이 요청하면 자동으로 활성화됩니다:

```
"클로드 스킬을 만들어줘"
"AI가 코드 변경사항을 기록하는 스킬 만들어줘"
"[요구사항] 스킬 만들어줘"
```

## 📁 생성되는 스킬 구조

```
생성된-스킬-이름/
├── SKILL.md                    # 메인 스킬 문서 (간결한 개요)
├── scripts/                    # 실행 가능한 스크립트
├── references/                 # 상세 문서 (Progressive Disclosure)
│   ├── detailed_guide.md       # 전체 기능 상세 설명
│   ├── examples.md             # 실전 예시
│   └── troubleshooting.md      # 문제 해결
└── assets/                     # 템플릿, 이미지 등
```

## ✨ 주요 특징

- ✅ **Progressive Disclosure**: SKILL.md는 간결, 상세 내용은 references/
- ✅ **모든 문서 한글 작성**
- ✅ **자동 생성 스크립트 포함**
- ✅ **일관성 있는 템플릿 제공**
- ✅ **Claude Code 호환**

## 📖 문서

- [SKILL.md](SKILL.md) - 스킬 사용 가이드
- [references/writing_guide.md](references/writing_guide.md) - 스킬 작성 가이드
- [references/template_structure.md](references/template_structure.md) - 템플릿 구조
- [references/examples.md](references/examples.md) - 실전 예시
- [references/troubleshooting.md](references/troubleshooting.md) - 문제 해결

## 💡 사용 예시

### 예시 1: 코드 분석 스킬

**요청**: "Python 코드를 분석해서 복잡도를 계산하는 스킬 만들어줘"

**결과**: 
- 스킬 이름: `python-complexity-analyzer`
- SKILL.md + references/ + scripts/ 자동 생성
- Claude Code에서 바로 사용 가능

### 예시 2: 문서 생성 스킬

**요청**: "회의록을 자동으로 정리하는 스킬 만들어줘"

**결과**:
- 스킬 이름: `meeting-notes-organizer`
- 템플릿, 예시, 스크립트 포함
- 디렉토리 형태로 바로 사용

## 🔧 생성된 스킬 사용하기

```bash
# 생성된 스킬을 Claude Code 스킬 폴더로 이동
mv 생성된-스킬-이름 ~/.claude/skills/

# Claude Code에서 자동으로 인식
# "스킬 트리거 문구" 입력
```

## ⚠️ 주의사항

1. **스킬 이름**: kebab-case 사용 (예: my-skill-name)
2. **SKILL.md**: 500줄 이하 유지 (길어지면 references/로 분리)
3. **인코딩**: 모든 파일 UTF-8
4. **Progressive Disclosure**: 항상 준수

## 📝 라이선스

MIT License
