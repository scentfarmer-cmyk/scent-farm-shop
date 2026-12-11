# 센트팜 자사몰 작업 기록

2026년 12월 11일 기준 · 한국 시간

[센트팜 공식몰](https://scentfarm.co.kr/)의 디자인 개편, 상품 운영, 검색 설정을 정리한 인수인계 기록입니다. 카페24 관리자에서 직접 적용한 변경도 포함합니다.

## 시작점과 기존 GitHub 기록

- [초기 카페24 반응형 스킨](https://github.com/scentfarmer-cmyk/scent-farm-shop/commit/dcb4be1e3ae6e3076702188e3b65a25d2d89d735)은 네이버 브랜드스토어의 상품 진열 방식을 참고한 H안을 바탕으로 만들었습니다. `preview/`에는 디자인 미리보기, `skin/`에는 카페24 템플릿과 스타일이 있습니다.
- 기존 `main`에는 [키보드 포커스 및 디자인 기준](https://github.com/scentfarmer-cmyk/scent-farm-shop/commit/d0b5bd676f83e3632a2e041d57b9afe314cef472), [카카오톡 채널·상담 연결](https://github.com/scentfarmer-cmyk/scent-farm-shop/commit/6b4f264230f10dddd056952cefa37f2b271ef555), [상품 목록·가격 표시 및 네이버 인증 변경](https://github.com/scentfarmer-cmyk/scent-farm-shop/commit/83ee9d93b51296b22e546941a19df1649bf6eb4f) 기록이 있습니다.
- [카페24 적용 작업 브랜치](https://github.com/scentfarmer-cmyk/scent-farm-shop/tree/cafe24-skin4-apply)와 [사무실 검토본 및 인수인계](https://github.com/scentfarmer-cmyk/scent-farm-shop/tree/codex/scentfarm-office-handoff)도 남아 있습니다. 검토본의 샘플 영상, 베스트 4개, YouTube 쇼츠 구성은 당시 시안입니다.

## 홈페이지

- 메인 영상 교체 요청은 초기 크리스마스 영상에서 `1211.mp4`로 변경됐습니다. 영상은 음소거 상태로 자동재생하고, 기존 ‘크리스마스 스토리 재생’ 버튼은 제거하는 방향으로 진행했습니다. 운영 홈은 전용 영상 플레이어를 불러옵니다.
- 모바일에서는 영상 양옆이 잘리지 않도록 원본 비율 전체가 들어오게 맞추고, 소리는 스피커 픽토그램 하나로 전환하도록 정리했습니다. 영상 화질 개선 요청도 있었으며, 최종 인코딩 해상도와 실기기에서의 체감 화질은 별도 검증이 필요합니다.
- 주 카테고리 글씨를 더 잘 보이도록 키우는 방향으로 정리했습니다. 메인 영상 아래 BEST 앞에 ‘센트팜 공식몰에서만 가능한 가격 / 네이버, 쿠팡보다 큰 혜택!’ 배너를 배치했고, 배경과 강조 문구를 손봤습니다.
- 카카오톡 채널 추가·회원가입 로고 배너는 갑자기 튀는 빨간 배경을 지적받아 중립 색으로 조정했습니다. 홈에는 BEST 8개를 표시하고, 기존 MD PICK 자리는 인기순 전체상품으로 바꿨습니다.
- 최상단에 **한국어 · English**를 붙였습니다. 운영 홈에서 두 언어 간 전환과 본문 안내 문구 변경을 확인했습니다. 선택은 브라우저에 저장되며, 영문은 홈 문구와 공통 메뉴에 적용됩니다. 카페24에는 한국어몰이 운영 중이며 상품 상세와 결제 화면은 한국어몰 기준입니다.

## 카테고리와 상품 진열

| 메뉴 | 운영 주소 | 구성 |
| --- | --- | --- |
| BEST | [/product/best-items.html](https://scentfarm.co.kr/product/best-items.html) | 홈과 별도의 목록에서 인기순 기준 30개 진열 |
| X-MAS | [/category/x-mas/46/](https://scentfarm.co.kr/category/x-mas/46/) | 상단 시즌 배너와 상품 목록 |
| OUTDOOR | [/category/outdoor/24/](https://scentfarm.co.kr/category/outdoor/24/) | 캠핑·피크닉 통합 |
| HOME | [/category/home/25/](https://scentfarm.co.kr/category/home/25/) | 이전 인테리어 메뉴를 HOME으로 표기 |
| PET | [/category/pet/51/](https://scentfarm.co.kr/category/pet/51/) | 신규 카테고리와 전용 배너 |
| 전체상품 | [/product/list.html?cate_no=23](https://scentfarm.co.kr/product/list.html?cate_no=23) | 인기순 목록 |

- 홈 BEST 앵커로만 이동하던 문제, 크리스마스 사진만 크게 표시되던 문제, 캠핑 링크가 크리스마스로 연결되던 문제를 수정하는 작업을 진행했습니다. 카테고리명은 이모지 없이 표시하고 배너 아래 해당 상품을 진열하는 구조입니다.
- 기존 정기배송, 피크닉, 인테리어·아웃테리어 명칭은 주 메뉴에서 정리했습니다. 카테고리 정렬은 **인기순, 최신등록순, 높은가격순, 낮은가격순, 후기많은순** 다섯 가지입니다. PC는 4열, 상품 카드 동작은 하트와 장바구니를 노출합니다.
- **센트팜 스마트스토어 인기순 연동**은 매일 오전 8시로 예약되어 있고 활성 상태를 확인했습니다. 범위는 홈 BEST 8개, BEST 목록 30개, 전체상품과 카테고리별 인기순입니다. 예약 상태와 실제 상품 순위 갱신은 별도로 확인해야 합니다.

## 배너, 로고, 회원 화면

- X-MAS는 제공된 스튜디오 사진을 밝고 따뜻하게 보정했습니다. OUTDOOR는 제공된 텐트 사진을 사용했습니다. HOME은 낮은 해상도로 전달된 이전 이미지 대신 새 고해상도 배너를 제작했고, PET도 전용 배너를 새로 만들었습니다. 각 배너는 해당 상품 분류 상단 교체용입니다.
- 로그인·회원가입·마이페이지·장바구니에는 숲속 천 사진 대신 센트팜 유튜브 메인 배너의 가족 캠핑 일러스트를 사용했습니다. 로고, 슬로건과 등장인물이 잘 보이도록 배치했습니다. 제공받은 `Right logo.svg` 로고를 반영한 16:9 배너는 2048×1152px 이상, 6MB 이하 기준으로 제작을 요청받았습니다.
- 홈과 카테고리의 로고는 산타모자가 들어간 크리스마스 로고로 통일했습니다. 배경이 투명한 PNG를 적용하고 빨강·초록을 밝게 조정했습니다. 하단 슬로건은 **FOR BETTER DAYS OFF**로 변경했습니다.
- 작업 폴더의 주요 결과물 이름은 아래와 같습니다. 운영몰 리소스 경로와 교체할 파일명은 카페24에서 함께 확인합니다.

| 용도 | 작업 파일 |
| --- | --- |
| X-MAS 보정 이미지 | `scentfarm-xmas-warm.jpg` |
| OUTDOOR · HOME · PET | `scentfarm-category-outdoor.jpg`, `scentfarm-category-home-hd.jpg`, `scentfarm-category-pet.jpg` |
| 회원·장바구니 배너 | `scentfarm-account-youtube.jpg` |
| 유튜브 브랜드 배너와 모바일 버전 | `scentfarm-banner-right-logo.jpg`, `scentfarm-banner-right-logo-mobile.jpg` |
| 자사몰용 슬로건 로고 | `scentfarm-for-better-days-off-cafe24.png` |
| 네이버 PC · 모바일용 로고 | `scentfarm-for-better-days-off-naver-pc.png`, `scentfarm-for-better-days-off-naver-mobile.png` |

## SCENTFARM STORY

- 최종 제목은 **SCENTFARM STORY**입니다. 채널 버튼은 각각 아이콘과 **YouTube**, **Instagram** 이름을 표시합니다. [센트팜 YouTube](https://www.youtube.com/channel/UCSB-vKr6muQAp8WDfcBp1kA/shorts) · [센트팜 Instagram](https://www.instagram.com/scentfarm_camping/)
- 홈에서 바로 재생되는 영역은 인스타그램 공식 릴스 4개를 삽입했습니다. YouTube는 채널 링크로 연결합니다. 운영 홈에서 릴스 4개의 재생을 확인했습니다. [릴스 목록](https://www.instagram.com/scentfarm_camping/reels/)

## 가격과 판매 상품

- 네이버 스마트스토어 기준 가격에서 3%를 할인하고, 계산한 판매가를 **가장 가까운 10원 단위로 반올림**했습니다.
- 자사몰에서 제외 요청을 받은 6개는 판매 화면에서 숨겼습니다. 가격 반영 확인 당시 자사몰의 노출 대상은 87개였습니다.

## 웹사이트 인증과 AI 검색

- 공개 홈의 `<head>`에 `business-profile-verification` 메타 태그를 카페24 공통 레이아웃으로 게시했고, 실제 공개 응답에 정확히 반영된 것을 확인했습니다. 태그 게시가 이 기록의 확인 범위입니다.
- 카페24 **쇼핑몰 설정 → 기본 설정 → 검색 엔진 최적화(SEO) → 고급설정 → 검색로봇 접근 제어**에서 PC·모바일의 `robots.txt`에 `OAI-SearchBot`의 `Allow: /`를 추가했습니다. 관리자·API·회원 페이지 등 기존 수집 제외 경로도 해당 봇 규칙에 유지했습니다. [공개 robots.txt](https://scentfarm.co.kr/robots.txt)

## 다음 수정 때 확인할 위치

1. 카페24 스마트디자인의 운영 스킨에서 홈 `index.html`과 공통 `layout/basic/layout.html`을 확인합니다. 스토리와 홈 안내는 홈 파일에, 상단 메뉴·공통 로고·인증 태그는 공통 레이아웃에 있습니다.
2. 카페24 상품 진열과 분류에서 홈 BEST 8개, BEST 목록 30개, 카테고리별 순서를 확인합니다. 현재 운영 설정을 확인한 뒤 저장소의 초기 예시를 참고합니다.
3. 홈페이지와 설정을 저장했는데 이전 내용이 보이면 카페24에서 해당 주소의 캐시를 갱신합니다. 이후 공개 주소에서 한·영 전환, 릴스 재생, 상품 분류 이동, 인증 태그 및 `robots.txt`를 확인합니다.
