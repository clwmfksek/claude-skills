# claude-skills

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

한글 기반 Claude Code 스킬 생성 및 관리 도구 모음입니다. Claude Code에서 사용할 수 있는 다양한 스킬들을 쉽게 생성하고 관리할 수 있습니다.

## 📦 포함된 스킬들

### 🛠️ Korean Skill Creator (한글 스킬 생성기)
Claude Code용 한글 스킬을 자동으로 생성하는 도구입니다.

**주요 특징:**
- ✅ **한글 문서 자동 생성**: 모든 문서가 한국어로 작성됩니다
- ✅ **Progressive Disclosure**: 간단한 개요부터 상세한 기술 문서까지 계층적 구조
- ✅ **실전 예시 포함**: 다양한 난이도의 사용 예시 제공
- ✅ **자동 템플릿 생성**: 일관성 있는 스킬 구조 자동 생성
- ✅ **Claude Code 호환**: 바로 사용할 수 있는 디렉토리 형태 스킬 생성

**생성되는 스킬 구조:**
```
스킬-이름/
├── SKILL.md                    # 메인 스킬 문서 (간결한 개요)
├── scripts/                    # 실행 가능한 스크립트
├── references/                 # 상세 문서 (Progressive Disclosure)
│   ├── detailed_guide.md       # 전체 기능 상세 설명
│   ├── examples.md             # 실전 예시 모음
│   ├── api_reference.md        # API 기술 문서
│   └── troubleshooting.md      # 문제 해결 가이드
└── assets/                     # 템플릿, 이미지 등 리소스
```

## 🚀 빠른 시작

### 1. 설치

```bash
# 저장소 클론
git clone https://github.com/your-username/claude-skills.git
cd claude-skills

# 스킬 생성기 설치 (선택사항)
# Korean Skill Creator를 Claude Code 스킬 폴더에 복사
cp -r korean-skill-creator ~/.claude/skills/
```

### 2. 새로운 스킬 생성

Korean Skill Creator를 사용하여 새로운 스킬을 생성합니다:

```bash
# Claude Code에서
"클로드 스킬을 만들어줘"
"AI가 코드 변경사항을 기록하는 스킬 만들어줘"
"[요구사항] 스킬 만들어줘"
```

또는 직접 스크립트 실행:

```bash
cd korean-skill-creator
python scripts/create_skill.py my-skill "스킬 설명" "스킬 개요" /output/path
```

### 3. 생성된 스킬 사용

```bash
# 생성된 스킬을 Claude Code 스킬 폴더로 이동
mv 생성된-스킬-이름 ~/.claude/skills/

# Claude Code에서 자동 인식 및 사용
```

## 📖 사용 예시

### 예시 1: 코드 변경사항 시각화 스킬

**요청**: "AI가 코드 변경사항을 기록해서 그걸 시각적으로 보여주는 로컬 사이트를 만드는 클로드 스킬 만들어줘"

**결과**:
- 스킬 이름: `code-change-visualizer`
- 기능: Git diff 분석, HTML 시각화, 로컬 웹 서버
- 생성 파일: SKILL.md, scripts/, references/, assets/

### 예시 2: 회사 문서 템플릿 스킬

**요청**: "우리 회사 공식 문서 템플릿으로 보고서를 자동 생성하는 스킬 만들어줘"

**결과**:
- 스킬 이름: `company-doc-templates`
- 기능: 주간 보고서, 제안서, 회의록 자동 생성
- 템플릿: 회사 로고, 표준 폰트, 고정 레이아웃 지원

### 예시 3: API 문서 자동 생성 스킬

**요청**: "FastAPI 코드에서 자동으로 한글 API 문서를 생성하는 스킬"

**결과**:
- 스킬 이름: `fastapi-doc-generator`
- 기능: FastAPI 코드 파싱, 엔드포인트 추출, 한글 문서 생성
- 출력: Markdown/HTML 형식

## 🏗️ 스킬 구조 및 원칙

### Progressive Disclosure 원칙

모든 스킬은 다음 구조를 따릅니다:

1. **SKILL.md**: 개요 및 기본 사용법 (500줄 이하)
2. **references/**: 상세 문서들 (제한 없음)
   - `detailed_guide.md`: 전체 기능 설명
   - `examples.md`: 난이도별 예시
   - `api_reference.md`: 기술 문서
   - `troubleshooting.md`: 문제 해결

### 스킬 이름 규칙

- **형식**: kebab-case (예: `my-skill-name`)
- **언어**: 영문 사용 (한글 불가)

### 파일 구성

- **scripts/**: Claude가 실행하는 코드 (Python, Bash 등)
- **assets/**: Claude가 참조하는 파일 (템플릿, 이미지 등)
- **references/**: 상세 문서들

## 📚 문서

- [Korean Skill Creator README](korean-skill-creator/README.md) - 스킬 생성기 상세 설명
- [SKILL.md](korean-skill-creator/SKILL.md) - 스킬 생성기 메타데이터
- [작성 가이드](korean-skill-creator/references/writing_guide.md) - 스킬 작성 방법
- [템플릿 구조](korean-skill-creator/references/template_structure.md) - 스킬 구조 템플릿
- [실전 예시](korean-skill-creator/references/examples.md) - 다양한 생성 예시
- [문제 해결](korean-skill-creator/references/troubleshooting.md) - FAQ 및 트러블슈팅

## 🔧 시스템 요구사항

- **Python**: 3.8 이상
- **Claude Code**: 최신 버전
- **운영체제**: Linux, macOS, Windows
- **인코딩**: UTF-8 (모든 파일)

## 🤝 기여하기

1. Fork this repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

### 스킬 기여 가이드

- 새로운 스킬 추가 시 `korean-skill-creator`를 사용하여 생성
- 모든 문서는 한국어로 작성
- SKILL.md는 500줄 이하 유지
- Progressive disclosure 원칙 준수

## 📄 라이선스

이 프로젝트는 MIT 라이선스 하에 있습니다. 자세한 내용은 [LICENSE](LICENSE) 파일을 참조하세요.

## 🙋‍♂️ 문의 및 지원

- **Issues**: 버그 리포트 및 기능 요청
- **Discussions**: 일반적인 질문과 토론
- **Wiki**: 추가 문서 및 튜토리얼

---

**Claude Code와 함께 더 효율적인 개발을 경험하세요! 🚀**
