# Asuka NERV Widget v2 — 엔트리플러그 세트 (KLWP + KWGT 조립용 에셋)

갤럭시 홈 화면용 「아스카 뮤즈 위젯」 v2 에셋. `#ai-회의실` 스레드(1797780440.237039)의 KIM 지시 —
벤치마크 [`@svaha_paritta/post/DhK0slmk2Zt`](https://www.threads.com/@svaha_paritta/post/DhK0slmk2Zt) (2026-12-21, 풀스크린 NERV 터미널 + 홈화면 작은 위젯 세트) — 에 맞춰 원화·GIF·레이아웃 목업을 새로 뽑았다.

- **v1과의 차이**: v1(864×1152 세로, 전신 전좌석 구도, 앰버 UI가 이미지에 구워짐) → v2는 **벤치마크처럼 5:4 클로즈업(얼굴·상반신이 패널을 채움)** + **엔트리플러그 내부 디테일** + **UI 오버레이가 없는 깨끗한 원화**(NERV 터미널 UI는 KLWP/KWGT가 위에 얹는 구조). 홈화면용 1:1 미니 세트와 풀스크린 목업·좌표 가이드가 추가됐다.
- 인물·배경·프레이밍은 5프레임 모두 동일하며, 프레임 간 변경 부위만 교체된다(눈·입·손·팔).
- 팬아트 개인 위젯 용도. 공식 라이선스 작품 아님. 민감정보 없음.

## 폴더 구성

```
asuka-widget-v2/
├─ README.md                    ← 이 문서 (배치 가이드 + 좌표 + 대사 + 조립법)
├─ gif-preview-sheet-v2.png     ← 한 장 프리뷰 시트 (1800×2300)
├─ terminal-layout-mockup.png   ← 풀스크린 NERV 터미널 목업 (1080×2400)
├─ home-widget-mockup.png       ← 홈화면 미니 위젯 목업 (1080×1500, idle/alert 2종)
├─ frames/                      ← 큰 AVATAR WINDOW용 원화 5장 (1120×895, 5:4)
│   ├─ 01-base-idle.png · 02-blink.png · 03-point.png · 04-stretch.png · 05-talk.png
├─ mini/                        ← 홈화면 작은 위젯용 원화 3장 (1024×1024, 1:1)
│   ├─ mini-idle.png · mini-blink.png · mini-alert.png
├─ asuka-*.gif                  ← 큰 창 루프 GIF 5종 (800×640)
├─ mini-idle.gif · mini-alert.gif ← 미니 위젯 루프 GIF 2종 (480×480)
├─ make_gifs_v2.py · make_mockups.py · make_preview_sheet.py ← 재현 스크립트 (Pillow)
```

## 에셋 목록

### 1) 큰 AVATAR WINDOW 세트 — 원화 5장 (1120×895, 5:4) + 루프 GIF 5종 (800×640, 5:4)

| 파일 | 용도 | 루프 GIF | 프레임 타이밍(ms) | 루프 | 용량 |
|---|---|---|---|---|---|
| `asuka-idle.gif` | 기본 대기 · 자연 깜빡임 2회 | 800×640 | 2300→60→110→60→760→60→110→60 | 3.52s · 8f | 2.17 MB |
| `asuka-blink.gif` | 졸린/눈감기 느낌 | 800×640 | 700→80→1080→80 | 1.94s · 4f | 1.09 MB |
| `asuka-point.gif` | 사용자 지목(손가락질) | 800×640 | 760→70→1100→70 | 2.00s · 4f | 1.23 MB |
| `asuka-stretch.gif` | 기지개(충전 중 등) | 800×640 | 800→70→1400→70 | 2.34s · 4f | 1.19 MB |
| `asuka-talk.gif` | 말하기 입모양 플랩 | 800×640 | 130→110→100→120→170→490 | 1.12s · 6f | 1.85 MB |

원화 5장(전부 1120×895):
1. `frames/01-base-idle.png` — 엔트리플러그 파일럿석 클로즈업, 자신만만한 미소로 정면 응시. A10 인터페이스 클립, 붉은 플러그슈트, 좌측 청록 홀로그램·우상단 적색 경고등 림라이트, 배경에 계기 패널·케이블.
2. `frames/02-blink.png` — 눈을 지그시 감고 잔잔한 미소 (베이스에서 눈·입만 변경).
3. `frames/03-point.png` — 오른손 검지를 화면(사용자) 쪽으로 내밀며 당차게 지목.
4. `frames/04-stretch.png` — 양팔을 머리 위로 뻗어 기지개, 눈 감고 환하게 웃음.
5. `frames/05-talk.png` — 입을 벌리고 신나게 말하는 표정.

> GIF는 5프레임 공용 256색 팔레트(MAXCOVERAGE, 눈 파랑 보존) + Floyd–Steinberg 디더링, `loop=0`, `optimize=True`, 전환 구간은 50% 블렌드 프레임으로 부드럽게 이어 붙였다.

### 2) 홈화면 작은 위젯 세트 — 원화 3장 (1024×1024, 1:1) + 루프 GIF 2종 (480×480)

| 파일 | 용도 | 해상도 | 타이밍 · 길이 | 용량 |
|---|---|---|---|---|
| `mini/mini-idle.png` | 미니 기본 원화 (잔잔한 미소) | 1024×1024 | 정지 | 1.58 MB |
| `mini/mini-blink.png` | 미니 눈감기 원화 | 1024×1024 | 정지 | 1.55 MB |
| `mini/mini-alert.png` | 미니 경고 원화 (찌푸린 눈·붉은 경광등 강조) | 1024×1024 | 정지 | 1.58 MB |
| `mini-idle.gif` | 미니 기본 루프 (깜빡임 2회) | 480×480 | 3420ms · 8f | 0.85 MB |
| `mini-alert.gif` | 미니 경고 펄스 루프 (붉은 경광 펄스 + CRT 글리치 1컷) | 480×480 | 1800ms · 8f | 1.01 MB |

### 3) 목업·프리뷰
- `gif-preview-sheet-v2.png` (1800×2300) — 원화 5 + 미니 3 + GIF 5 + 목업 2를 한 장에 정리한 컨택트 시트.
- `terminal-layout-mockup.png` (1080×2400) — 풀스크린 NERV 터미널 배치 예시 (아래 좌표 그대로 구현하면 동일 레이아웃).
- `home-widget-mockup.png` (1080×1500) — 홈화면 캘린더 + 아스카 미니 위젯(idle / alert 두 상태) 배치 예시.

---

## 1. 디자인 시스템 (벤치마크에서 추출)

벤치마크 `@svaha_paritta` 캡처(`refs/` 로컬 보관)에서 읽은 문법:

- **배경**: 순흑에 가까운 `#07060C` + 아주 옅은 보라 격자(64px, 6~8% 알파).
- **3색 문법**: 앰버/네온 그린(수치·상태) + 보라(라벨) + 경고 적색(도트·배지). 아스카 테마는 플러그슈트 레드(#D8262E)가 이미지를 지배하므로 UI는 벤치마크와 같은 **네온 그린 `#58FF7A` + 보라 `#A97BFF`**를 그대로 쓴다.
- **폰트**: 벤치마크는 도트매트릭스 모노 계열. 대체: 본문 라벨 `Noto Sans Mono CJK KR` / 숫자·시계 `Liberation Mono Bold` (또는 기기에서 `DSEG7`, `Share Tech Mono`, `Fira Code`). 한글 본문 `Noto Sans CJK KR`.
- **프레임**: `border-radius: 0~4px` 각진 박스, 1~2px 보라 테두리 `#3E2E68`, 패널 배경 `#120E1E`.
- **오버레이** (원화 위에 얹는 것, 원화 자체에는 텍스트 없음):
  - 코너 L 브래킷(그린 4px, 54px 팔, 인셋 14px)
  - `● CAM_02 · ENTRY PLUG` (적색 도트 + 그린 모노)
  - 우하단 `TOUCH` 태그
  - 미세 CRT 스캔라인(4~5px 간격, 7~10% 알파)
- **상태 배지**: `● SIGNAL STABLE / 통신안정` (그린, 테두리 `#46DC6E`) ↔ 전환 중 `● SIGNAL UNSTABLE / 통신 불안정` (적색, 테두리 `#FF3E3E`).

### 색상 토큰
| 토큰 | HEX | 용도 |
|---|---|---|
| bg | `#07060C` | 화면 배경 |
| panel | `#120E1E` | 패널·박스 |
| border | `#3E2E68` | 패널 테두리 |
| purple | `#A97BFF` | 라벨·캡션 |
| purple-dim | `#8C7ABC` | 보조 텍스트 |
| green | `#58FF7A` | 수치·상태·게이지 |
| green-dark | `#163A22` | 게이지 빈칸 |
| text | `#EEEAFF` | 본문·제목 |
| red | `#FF3E3E` | 경고 |
| amber | `#FFB347` | 강조(선택) |

---

## 2. 풀스크린 NERV 터미널 레이아웃 (기준 캔버스 1080×2400)

`terminal-layout-mockup.png`와 같은 좌표. KLWP 요소 위치를 px(또는 1080px 폭 기준 비율)로 옮겨 잡으면 된다.

| 영역 | 박스 (x0,y0 – x1,y1) | 내용 · 스타일 |
|---|---|---|
| 상태바 | 0,20 – 1080,56 | 좌: `20:36` (30pt) / 우: 신호·배터리 |
| 헤더 NERV 로고 | 40,78 – 460,230 | `NERV` 104pt 이탤릭, 핑크 `#FF7AE5` + 글로우, 아래 `EVA-02 · ASUKA TERMINAL` (22pt, tracked, purple-dim) |
| 디지털 시계 박스 | 592,96 – 900,190 | 테두리 그린 2px, `20:36` 66pt 그린 + `:09` 38pt 화이트. **KWGT 시계 오버레이 자리** |
| 새로고침 버튼 | 912,96 – 1000,190 | 테두리 보라, 원형 화살표(그린) |
| 날짜 | 우측 정렬, 700,200 – 1014,236 | `12월 21일 월요일` 28pt purple-dim |
| AVATAR WINDOW 패널 | 40,250 – 1040,1420 | 배경 `#120E1E`, 테두리 `#3E2E68` 2px |
| ↳ 패널 타이틀 | 64,270 | `AVATAR WINDOW` 40pt white tracked, 아래 `EVA-02 PILOT · 아스카 랑` 22pt purple-dim (y=326) |
| ↳ SIGNAL 배지 | 706,264 – 1014,350 | 그린 테두리 박스, `● SIGNAL STABLE` 24pt + `통신안정` 24pt (전환 시 적색 `SIGNAL UNSTABLE / 통신 불안정`) |
| ↳ **아바타 아트** | **62,372 – 1018,1136** (956×764, 5:4) | `asuka-*.gif` 5종 중 상태별 1개를 꽉 채워 배치. 코너 브래킷·CAM 라벨·TOUCH·스캔라인은 오버레이 |
| ↳ CAM 라벨 | 96,402 – 492,454 | `● CAM_02 · ENTRY PLUG` (적 도트 + 그린 24pt) |
| ↳ TOUCH 태그 | 880,1086 – 984,1108 | `TOUCH` 20pt |
| ↳ 대사 스트립 | 64,1158 – 1014,1390 | `● ASUKA` 24pt purple + 본문 38pt white 2줄 + 깜빡이는 그린 커서 블록(40×42). 타이핑 효과 |
| 날씨 박스 | 40,1444 – 528,1640 | `WEATHER · 서울 날씨` 22pt / `-2°C · 맑음` 46pt / `최고 — · 최저 -7° · 강수 1%` 22pt |
| 다음 일정 박스 | 552,1444 – 1040,1640 | `NEXT · 다음 일정` / `일정 없음` / `오늘은 비워둔 하루` |
| SYNC RATE 박스 | 40,1660 – 1040,1850 | `SYNC RATE · 재미용 수치` + 우측 `기분 좋음 · 터치 4회` / `44.1%` 62pt 그린 / 24칸 블록 바(채움 11칸, 빈칸 `#2E224E`) |
| 하단 탭 | y=1876 – 2044, 5개 (각 190×168, 간격 8) | `대사 · 기분 · 응원 · 날씨 · 일정` (아이콘 + 라벨). 선택 탭 아이콘만 그린 |
| 푸터 | 40,2072 | `NERV GENTAI TERMINAL 02  /  PLEASE WAIT....` 22pt purple-dim |
| 제스처 바 | 420,2166 – 660,2178 | 홈 인디케이터 |

**게이지 계산**: 블록 24칸 기준 `채움 칸수 = round(ratio / 100 × 24)` (44.1% → 11칸). 만들 때는 24칸 각각을 KLWP/KWGT 도형 또는 `progress`로 두고 `ratio >= (i+0.5)×100/24`이면 그린, 아니면 `#2E224E`.

### KLWP 조립 순서
1. 배경: 순흑 `#07060C` + (선택) 64px 격자 오버레이.
2. **아바타 이미지(GIF)**: 956×764, 위치 (62,372). 기본 `asuka-idle.gif`.
3. 오버레이 그룹(아바타 위): 코너 브래킷 4개, `CAM_02` 라벨, `TOUCH`, 스캔라인 스트립(선택).
4. SIGNAL 배지 텍스트(상태에 따라 `STABLE`↔`UNSTABLE`, 색 그린↔적색).
5. 대사: 텍스트 + `typewriter` 효과(또는 `tc(typing)` + `$tc(len, ...)$` 트릭) + 커서 블록 깜빡임(`$if(fl(0.5), ...)$` 또는 500ms 애니메이션).
6. 날씨/일정 박스, SYNC RATE 박스(텍스트 + 24칸 블록), 하단 탭 5개, 푸터.

### 상태 머신 (GIF 교체 규칙)
| 상태/트리거 | 표시 GIF | 비고 |
|---|---|---|
| 기본 | `asuka-idle.gif` | 3.52초 루프 |
| 대사 타이핑 중 / 탭 「대사」 | `asuka-talk.gif` | 타이핑 끝나면 idle 복귀 |
| 아바타 탭(터치) | `asuka-point.gif` 또는 `asuka-talk.gif` | 2초쯤 뒤 idle 복귀, 대사 랜덤 교체 |
| 배터리 ≤ 30% 또는 장시간 무입력 | `asuka-blink.gif` | 졸린 상태 |
| 충전 중 | `asuka-stretch.gif` | |
| 경고(일정 임박·알림·`SIGNAL UNSTABLE`) | `asuka-stretch` 대신 `mini-alert` 톤 사용 권장 | 홈 위젯은 `mini-alert.gif` |

**글리치 전환**: 포즈가 바뀔 때 150~200ms 동안 ① 현재 프레임에 가로 슬라이스 시프트 + 적 스캔라인 (KLWP `morph`/`scroll` 또는 별도 글리치 PNG 1장) ② SIGNAL 배지를 `UNSTABLE`(적색)로 ③ 대사 한 줄을 `- - SIGNAL INTERRUPTED - -`로 → 이후 새 GIF·`STABLE` 복귀. `mini-alert.gif`의 글리치 컷이 그 예시다.

**랜덤 대사**: 대사 목록을 KLWP `list`에 넣고 `$lm(list, rnd, ...)$`류 랜덤 인덱스로 고르면 된다(벤치마크는 60개 이상, 아래 5번에 아스카 말투 예시 24줄 수록).

---

## 3. KWGT 오버레이 (시계·날짜·날씨·배터리)

| 요소 | 위치 (1080 기준) | 스타일 | KWGT 힌트 |
|---|---|---|---|
| 디지털 시계 | 612,104 (`20:36` + `:09`) | 그린 `#58FF7A` 66pt mono bold / 초는 38pt white | `$df(HH:mm)$` + `$df(ss)$` |
| 날짜 | 1014 우측정렬, y=200 | purple-dim 28pt | `$df(M월 d일 EEEE)$` (한글 로케일) |
| 날씨 | 64,1510 (`-2°C · 맑음`) | 46pt white, 서브 `최고 — · 최저 -7° · 강수 1%` 22pt | 날씨 공급자 `$wi(...)$`로 현재기온·최고/최저·강수확률 |
| 다음 일정 | 576,1510 | 46pt white | 캘린더 공급자(`$ci(...)$`) 첫 일정, 없으면 `일정 없음` |
| SYNC RATE 수치 | 64,1726 | 62pt 그린 | 재미용 수치(예: 배터리 %·걸음 수·임의 랜덤) |
| 기분·터치 횟수 | 800,1680 우측정렬 | 22pt purple-dim | `기분 좋음 · 터치 $tf(...)$회` |
| 배터리(작게) | 상태바 우측 | 그린 | `$bi(level)$` |

> 함수명은 KWGT 버전에 따라 다를 수 있으니 에디터의 자동완성에서 확인해 쓸 것.

---

## 4. 홈화면 작은 위젯 (2×1, 기준 960×360 @1080폭)

`home-widget-mockup.png`의 위젯 2종이 그 예시.

- **크기**: 960×360 (1080px 폭 기준) → 360dp 폭 폰에서 2×1 위젯(약 320×120dp)에 해당. 모서리 36px 라운드, 배경 `#100D1A` + 보라 3px 테두리(idle) / 적색 3px 테두리(alert).
- **레이아웃**:
  - 우측 이미지: 340×340 정사각, 모서리 28px 라운드, 우측 10px 여백 → **`mini-idle.gif`**(또는 `mini-alert.gif`). `mini-idle.gif`는 0.85MB로 가볍다.
  - 좌측 텍스트 (x=100부터):
    - `● EVA-02 LINK ONLINE` (그린 22pt) / 경고 시 `● SIGNAL UNSTABLE` (적색)
    - `12.21 MON  -2°C` (12.21 white 58pt · MON purple 44pt · -2°C 그린 54pt)
    - `SYNC RATE 44.1%` (purple 22pt + 그린 36pt) + 10칸 미니 블록 바
    - `맑음 · 서울` (28pt white)
    - `최고 — 최저 -7° · 강수 1%` (20pt purple-dim)
    - `일정 없음` (그린 26pt) / 경고 시 `⚠ 경고 : 재진입 확인` (적색)
- **구현**: KLWP면 960×360 스택에 이미지(`mini-*.gif`) + 텍스트를, KWGT면 `Image` 요소에 `mini-idle.gif`를 넣고 그 옆에 텍스트를 배치. 캘린더 위젯은 기존 위젯(벤치마크와 동일하게 상단에 `12월` 캘린더 + `SYNC RATE` 표시)을 그대로 두고 그 아래에 아스카 위젯을 놓는 구성을 목업에 맞췄다.
- **상태 전환**: 배터리 ≤ 30% · 경고 일정 · `SIGNAL UNSTABLE`일 때 이미지를 `mini-alert.gif`로, 테두리·도트를 적색으로.

---

## 5. 대사 예시 (아스카 말투 · 24줄)

| 태그 | 대사 |
|---|---|
| idle | 어깨 펴. 그 자세로 있으면 나까지 지루하잖아. |
| idle | 뭐 해? 시간 있으면 나 좀 봐 줘. |
| idle | 오늘도 무사히 연결됐네. …별거 아닌데 뿌듯하잖아. |
| idle | 이 정도 화면은 기본이지. 나를 누구라고 생각해? |
| blink | 하암… 잠깐만 눈 붙이자. 깨우면 알려 줘. |
| blink | 싱크로율이 좀 처지네. 기지개나 켜야겠다. |
| blink | …5분만. 딱 5분이야. |
| blink | 조용하네. 이런 날은 좀 쉬어도 괜찮지? |
| point | 너, 거기. 내가 말하는 거 제대로 듣고 있어? |
| point | 배터리부터 확인해. 그다음에 출격이야. |
| point | 오늘 일정은 내가 정해 줄게. 따라와. |
| point | 지금 바로 실행에 옮겨. 망설이면 늦어. |
| stretch | 후우— 머리 좀 식혔더니 개운하네! |
| stretch | 충전 중엔 방해 금지! 나도 같이 힘 빼는 중이야. |
| stretch | 기지개 한 번 켜고 다시 갈게. 금방이야. |
| stretch | 으음— 이거 좋은데? 내가 한가하단 뜻 아니야. |
| talk | 잠깐, 이거 봐. 진짜 중요한 거야. |
| talk | 오늘 날씨는 이래. 그러니까 얇게 입고 다니지 말라고. |
| talk | 일정 정리됐어. 하나씩 같이 해 보자. |
| talk | 뭐, 잘하고 있어. …한 번만 더 말하면 칭찬 안 해. |
| alert | 경고! 신호가 흔들려. 잠깐만 건드리지 마. |
| alert | SIGNAL UNSTABLE… 이정도면 괜찮은데? |
| alert | 재진입 확인 중. 나 혼자서도 충분해. |
| alert | 배터리 위험. 지금은 조용히 대기할게. |

---

## 6. Raw URL

- https://raw.githubusercontent.com/NOROOVIRUS/Ai-meeting-room/main/asuka-widget-v2/README.md
- https://raw.githubusercontent.com/NOROOVIRUS/Ai-meeting-room/main/asuka-widget-v2/gif-preview-sheet-v2.png
- https://raw.githubusercontent.com/NOROOVIRUS/Ai-meeting-room/main/asuka-widget-v2/terminal-layout-mockup.png
- https://raw.githubusercontent.com/NOROOVIRUS/Ai-meeting-room/main/asuka-widget-v2/home-widget-mockup.png
- https://raw.githubusercontent.com/NOROOVIRUS/Ai-meeting-room/main/asuka-widget-v2/asuka-idle.gif
- https://raw.githubusercontent.com/NOROOVIRUS/Ai-meeting-room/main/asuka-widget-v2/asuka-blink.gif
- https://raw.githubusercontent.com/NOROOVIRUS/Ai-meeting-room/main/asuka-widget-v2/asuka-point.gif
- https://raw.githubusercontent.com/NOROOVIRUS/Ai-meeting-room/main/asuka-widget-v2/asuka-stretch.gif
- https://raw.githubusercontent.com/NOROOVIRUS/Ai-meeting-room/main/asuka-widget-v2/asuka-talk.gif
- https://raw.githubusercontent.com/NOROOVIRUS/Ai-meeting-room/main/asuka-widget-v2/mini-idle.gif
- https://raw.githubusercontent.com/NOROOVIRUS/Ai-meeting-room/main/asuka-widget-v2/mini-alert.gif
- https://raw.githubusercontent.com/NOROOVIRUS/Ai-meeting-room/main/asuka-widget-v2/frames/01-base-idle.png
- https://raw.githubusercontent.com/NOROOVIRUS/Ai-meeting-room/main/asuka-widget-v2/frames/02-blink.png
- https://raw.githubusercontent.com/NOROOVIRUS/Ai-meeting-room/main/asuka-widget-v2/frames/03-point.png
- https://raw.githubusercontent.com/NOROOVIRUS/Ai-meeting-room/main/asuka-widget-v2/frames/04-stretch.png
- https://raw.githubusercontent.com/NOROOVIRUS/Ai-meeting-room/main/asuka-widget-v2/frames/05-talk.png
- https://raw.githubusercontent.com/NOROOVIRUS/Ai-meeting-room/main/asuka-widget-v2/mini/mini-idle.png
- https://raw.githubusercontent.com/NOROOVIRUS/Ai-meeting-room/main/asuka-widget-v2/mini/mini-blink.png
- https://raw.githubusercontent.com/NOROOVIRUS/Ai-meeting-room/main/asuka-widget-v2/mini/mini-alert.png

## 7. 재현 방법

```bash
# 1) 원화: 이미지 생성기로 01-base-idle.png 생성 후 02~05는 --edit로 포즈/표정만 변경
# 2) GIF: 800×640 (5:4) 다운스케일 → 5프레임 공용 256색 팔레트(MAXCOVERAGE) → 타이밍 지정 → loop=0
python3 make_gifs_v2.py
# 3) 목업 (Pillow, 시스템 폰트 Noto Sans CJK KR / Liberation Mono)
python3 make_mockups.py
# 4) 프리뷰 시트
python3 make_preview_sheet.py
```

> 벤치마크 캡처 원본(`refs/`)과 검수용 크롭(`tmpcheck/`)은 로컬 보관용이라 저장소에는 올리지 않는다.
