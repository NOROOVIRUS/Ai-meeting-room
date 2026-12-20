# Asuka NERV 위젯 — 레퍼런스 정리 & 루프 GIF 5종

갤럭시 홈 화면용 「아스카 뮤즈 위젯」(KLWP GIF + KWGT 시계·배터리) 조립용 에셋.
피클 이미지 생성 담당이 실제 검색 레퍼런스로 구도·UI를 잡고 생성·편집했다.

- 기준 해상도: **3:4 세로**
  - 원본 프레임 PNG: 864×1152 (`01-base-idle.png`만 동봉, 나머지 4종은 로컬 보관)
  - 루프 GIF 5종: **540×720** (KLWP 위젯 크기에 맞춘 다운스케일)
- 인물·배경·UI 프레임 위치는 5종 모두 동일하며, 변경된 부위만 교체된다(깜빡임·손가락질·기지개·입모양).
- 민감정보 없음. 팬아트 개인 위젯 용도이며 공식 라이선스 작품이 아니다.

## 파일 목록

| 파일 | 용도 | 해상도 | 프레임 타이밍(ms) | 루프 | 용량 |
|---|---|---|---|---|---|
| `asuka-idle.gif` | 기본 대기(자연 깜빡임 2회) | 540×720 | 1800 → 150 → 800 → 150 | 2.90초 | 1,003,012 B (약 980 KB) |
| `asuka-blink.gif` | 눈감기/졸린 느낌 루프 | 540×720 | 600 → 90(반투명) → 900 → 90(반투명) | 1.68초 | 915,340 B (약 894 KB) |
| `asuka-point.gif` | 손가락질 교차 루프 | 540×720 | 650 → 60(혼합) → 950 → 60(혼합) | 1.72초 | 937,704 B (약 916 KB) |
| `asuka-stretch.gif` | 기지개 교차 루프 | 540×720 | 750 → 70(혼합) → 1300 → 70(혼합) | 2.19초 | 993,616 B (약 970 KB) |
| `asuka-talk.gif` | 말하기 빠른 입모양 루프 | 540×720 | 120 → 150 → 110 → 150 → 350 | 0.88초 | 1,261,446 B (약 1,232 KB) |
| `01-base-idle.png` | 기준 베이스(대기) 원본 | 864×1152 | 정지 이미지 | — | 1,424,157 B |

GIF는 5종 모두 256색 공용 팔레트 + Floyd–Steinberg 디더링, `loop=0`(무한 반복), `optimize=True`.

### 프레임 5종 (로컬 제작 원본)
1. `01-base-idle.png` — 엔트리플러그 파일럿석에 앉아 정면을 바라보는 기본. 양손은 인덕션 레버 그립 위.
2. `02-blink.png` — 양눈을 지그시 감고 옅게 미소 짓는 표정(얼굴 영역만 변경).
3. `03-point.png` — 오른손 검지를 화면(사용자) 쪽으로 당차게 내밀며 자신만만한 미소.
4. `04-stretch.png` — 파일럿석에서 양팔을 머리 위로 쭉 뻗어 기지개, 눈을 감고 환하게 웃는 표정.
5. `05-talk.png` — 입을 살짝 벌리고 활기차게 말하는 표정 + 오른손 손바닥을 든 설명 손짓.

### Raw URL
- https://raw.githubusercontent.com/NOROOVIRUS/Ai-meeting-room/main/asuka-widget/asuka-idle.gif
- https://raw.githubusercontent.com/NOROOVIRUS/Ai-meeting-room/main/asuka-widget/asuka-blink.gif
- https://raw.githubusercontent.com/NOROOVIRUS/Ai-meeting-room/main/asuka-widget/asuka-point.gif
- https://raw.githubusercontent.com/NOROOVIRUS/Ai-meeting-room/main/asuka-widget/asuka-stretch.gif
- https://raw.githubusercontent.com/NOROOVIRUS/Ai-meeting-room/main/asuka-widget/asuka-talk.gif
- https://raw.githubusercontent.com/NOROOVIRUS/Ai-meeting-room/main/asuka-widget/01-base-idle.png
- https://raw.githubusercontent.com/NOROOVIRUS/Ai-meeting-room/main/asuka-widget/README.md

---

## 1. 레퍼런스 리서치 (실제 검색 결과)

### 1-1. Threads `@han.d.s.81` — 아스카 뮤즈 위젯 (직접 확인)
- 게시물: https://www.threads.com/@han.d.s.81/post/DhKIFISmAdN (2026-12-20, 프로필 https://www.threads.com/@han.d.s.81)
- 원문 요약: "요즘 뮤즈 꾸미기가 유행인듯해서 뮤즈랑 같이 사용량 때려박아서 만들어봤어. 아바타는 시키나미 아스카(비슷한 무언가) 애니매이션은 4-5가지가 랜덤으로 나와 … 대사는 총 190가지 정도. 화면 톡톡 터치하면 대사가 살짝 바뀌지. 짜증내거나 ㅋㅋ 웨젯도 추가해줬어."
- 첨부 화면에서 확인한 구도(296×640 세로 폰 스크린샷):
  - **배경**: 순흑에 가까운 어두운 톤 + 미세한 CRT 스캔라인.
  - **상단 바**: 좌측에 붉은 NERV 로고, 우측에 주황 앰버 디지털 시계(`13:59:05`)와 그 아래 작은 날짜(`12월 20일 일요일`) — 시계는 위젯(오버레이)이 얹히는 자리.
  - **아바타 창**: 주황 1px 프레임 박스. 좌상단 `AVATAR WINDOW / EVA-02 PILOT 아스카 랑`, 우상단 붉은 경고 박스 `⚠ SIGNAL UNSTABLE / 통신 불안정`.
  - **아바타 영상**: 스캔라인+적/청 색수차가 걸린 CRT 화면 안에 붉은 플러그수트 아스카 상반신. 좌상단 `● CAM_02 ENTRY PLUG` 모서리 브래킷, 하단 자막 줄(`어깨 펴. 그 자세로 있으면 나까지`)과 `● ASUKA` 태그.
  - **하단 패널**: `WEATHER 0°C · Partly Cloudy` / `NEXT 12/25 부평`, 그 아래 `SYNC RATE` 줄에 주황 블록 바(`1.7% · 오늘 0.11km · 160보`), 최하단 아이콘 탭(일정·루리랩·메모·날씨·로그인·설정)과 `NERV GENUIN TERMINAL 02 / PLEASE WAIT....` 푸터.
- 시사점: **검정+주황(앰버)+경고 적색** 3색, 얇은 각진 프레임, 상단 시계/하단 데이터 패널 여백, CRT 스캔라인·색수차가 핵심 문법. 이번 생성 이미지도 이 문법을 그대로 가져왔다.

### 1-2. 에반게리온 엔트리플러그 콕핏 구도
- Evangelion Wiki — Entry Plug: https://evangelion.fandom.com/wiki/Entry_Plug
  - 플러그 시트는 뒤쪽에 있고 싱크로율이 오르면 앞으로 나옴. 좌우 손잡이(인덕션 레버) 2개가 기본 조종 장치. **2호기는 전면/측면 화면이 분할된 인터페이스**(1호기는 연속 화면)라는 점 → 이번 작품에서 좌우 패널/전면 프레임을 분리해 표현.
  - 파일럿 시트 콘셉트 아트(야마시타 이쿠토): https://static.wikia.nocookie.net/evangelion/images/0/03/Entry_Plug_Seat_Ikuto_Yamashita.jpg/revision/latest?cb=20230814183659 — 등받이가 감싸는 버킷 시트, 어깨·무릎 라인.
- Entry Plug 갤러리(2호기 아스카 관련 컷): https://shinwikievangelionfr.miraheze.org/wiki/Entry_Plug/Galerie
- Monyker — "Asuka Eva 2 cockpit" (DeviantArt, 2019): https://www.deviantart.com/monyker/art/Asuka-Eva-2-cockpit-785804580 — 붉은 플러그 내부 + 아스카 정면 구도.
- Alexandre Ferra — "Evangelion Tribute: Asuka Cockpit" (2019): https://www.alexandreferra.com/portfolio/evangelion-tribute-asuka-cockpit/ — 붉은색 위주의 사실적 콕핏 렌더.
- Serika.art 아스카 파일럿슈트·콕핏 태그 예시: https://serika.art/image/896435
- 시사점: **붉은 플러그수트 + 어깨를 감싸는 짙은 회색/붉은 버킷 시트 + 좌우 레버 그립**을 기본 구도로 채택.

### 1-3. NERV / MAGI 터미널 UI (색·폰트·패턴)
- `mdrbx/nerv-ui` (React 디자인 시스템): https://github.com/mdrbx/nerv-ui — 팔레트 `nerv-black #000000`, `nerv-red #FF0000`, `nerv-orange #FF9900`, `nerv-green #00FF00`, `nerv-cyan #00FFFF`, `nerv-magenta #FF00FF`; `border-radius: 0` 각진 산업 디자인; CRT 스캔라인 오버레이; 경고 셰브런.
- `MattLoyeD/eva-ui` (npm `@mattloyed/eva-ui`): https://github.com/MattLoyeD/eva-ui · https://www.npmjs.com/package/@mattloyed/eva-ui — `HexGridBackground`(A.T.필드 육각 격자), `SyncRatioChart`(듀얼 사인 파형), `SyncProgressBar`(블록 LCD 게이지, 80%↑ 주황/95%↑ 적색), `MagiSystemPanel`(3열 투표 패널), `TargetingContainer`(L브래킷+십자선).
- `charlintosh/evangelion-ui-artboard`: https://github.com/charlintosh/evangelion-ui-artboard — 주황-온-블랙 HUD, 육각 격자, 깜빡이는 DANGER 라벨, 한자 오버레이.
- `nerv-base/dsh-theme-eva`: https://github.com/nerv-base/dsh-theme-eva — 2호기 배색 `red #d8262e`, `orange #f06a22`, 싱크로율 99.2% 표기.
- 시사점: **육각 격자(우측 패널), L브래킷·십자선 리티클, 하단 싱크로율 사인파 + 블록 바**를 생성 이미지 UI에 배치. 글자 깨짐을 피하려고 텍스트는 최소화하고 도형·파형 위주로 처리.

### 1-4. KLWP / KWGT 에바 위젯 사례
- OREFOLDER 홈 화면 컨테스트 2024 — rn9s "EVA-STYLE": https://orefolder.jp/2024/05/contest-2024-11/ — KLWP+Tasker 구성. 상단에 「활동 한계」 패널(배터리 잔량/충전까지 남은 시간)과 「주제어 감시 시스템」 패널(밝기·CPU·메모리·배터리 온도), 하단 음악 파형. → **KWGT에 시계·배터리를 얹는 현 구조와 같은 방향**.
- OREFOLDER 2020 — yoshiman "AAAWunder 모니터풍 홈" (Galaxy S9 · Nova Launcher · KLWP): https://orefolder.jp/2020/11/home2020-18/ — 갤럭시 기기에서 KLWP만으로 만든 에바 모니터 홈.
- XDA "[DEV] Evangelion NERV ROM port" (KLWP 배경 + KWGT 오버레이 조합 사례): https://xdaforums.com/t/dev-evangelion-nerv-rom-port.2290194/ — 배경/상태바는 KLWP, 배터리·날씨는 KWGT 오버레이.
- widgetopia 아스카 위젯: https://widgetopia.io/widget/asuka (tsuukii_, 2022) · https://widgetopia.io/widget/asuka-s (Skillet, 2022)
- エヴァスマホきせかえ 아스카 모델(Android 테마): https://www.androidblip.com/android-themes/jp.co.mediamagic.evahome_asuka.html
- 시사점: **KLWP는 배경·GIF·프레임, KWGT는 시계·배터리·상태 텍스트 오버레이**로 얹는 배치가 검증된 조합. 이미지 상·하단에 어두운 여백 밴드를 남겨 오버레이 가독성을 확보.

---

## 2. 생성 이미지에 반영한 구도·색감 규칙

1. **화면 비율 3:4 세로(864×1152)** — KLWP 위젯 4×5~5×6 배치에 맞춤. 인물은 상단 1/3~2/3에 크게, 하단 1/3은 UI 파형 패널.
2. **상단 밴드(약 0~105px @540×720)**: 좌측 붉은 엠블럼, 우측은 비워 둔 어두운 공간 → **KWGT 시계/날짜** 자리.
3. **본체**: 붉은 플러그수트(#d8262e 계열)+주황 액센트, 짙은 회색·검정 버킷 시트, 양손은 좌우 레버 그립. 정면 3/4 구도로 시선이 사용자를 향함.
4. **좌우 UI 패널**: 주황(#FF9900) 1px 각진 프레임, 좌측은 세로 게이지·리티클, 우측은 육각 격자 + 싱크로율 타깃 리티클.
5. **하단 밴드(약 545~660px @540×720)**: 주황 사인파(싱크로율) + 블록 바 + 미니 스파크라인 3분할 패널. 그 아래(약 660~720px)는 어두운 여백 → **KWGT 배터리/상태바** 자리.
6. **질감**: CRT 스캔라인, 미세한 붉은 림 라이트, 깨진 글자 없이 그래픽 위주(텍스트 0건).

## 3. KLWP + KWGT 배치 팁

- **KLWP**
  - GIF 5종 중 하나를 홈 화면 루트에 3:4 비율로 배치(가로 540px 기준 → 위젯 폭 약 180~220dp, 4~6행 높이). `Scale` 대신 원본 비율 유지.
  - GIF 요소가 버벅이면 같은 3:4 비율로 잘라 쓰거나, `asuka-idle.gif`(2.9초)처럼 프레임이 적은 쪽을 기본으로 둔다.
  - 애니메이션은 터치 트리거(예: 탭 시 `asuka-point.gif`로 교체, 충전 중 `asuka-stretch.gif`, 배터리 30% 이하 경고 상태에서 `asuka-talk.gif`)로 갈아끼우면 아스카 원본(4~5가지 랜덤 애니)처럼 쓸 수 있다.
  - 배경은 순흑(#000000) 또는 생성 이미지의 어두운 밴드와 같은 톤(#0b0705)으로 깔면 이음새가 없다.
- **KWGT**
  - **시계·날짜**: 상단 우측 여백(가로 55~95%, 세로 2~12%). 앰버 주황 `#FF9900`, 모노스페이스 계열 폰트 권장(예: DSEG7, Fira Code, Share Tech Mono). 크기는 위젯 폭의 22~28%.
  - **배터리**: 하단 밴드(가로 55~95%, 세로 92~98%)에 `#FF9900` 또는 30% 이하일 때 `#FF0000`. 「활동 한계」처럼 남은 시간·%로 표시해도 좋다.
  - 좌상단 붉은 엠블럼과 겹치지 않도록 시계는 반드시 우측에만 둔다. 좌측은 세로 게이지 패널이 있어 피한다.
- **주의**: 원본 프레임(864×1152)은 여백까지 포함이므로 GIF와 같은 크롭(전체 프레임)을 써야 위치가 어긋나지 않는다.

## 4. 재현 방법 (로컬)
- 원본 프레임: 864×1152 PNG 5장 (`01-base-idle.png` ~ `05-talk.png`), `images` 명령으로 01 생성 후 02~05는 `--edit 01-base-idle.png`로 편집.
- GIF 빌드: `python3 make_gifs.py` (Pillow, 540×720 다운스케일 → 5종 공용 256색 팔레트 → 프레임별 duration 지정 → `optimize=True, loop=0`).
