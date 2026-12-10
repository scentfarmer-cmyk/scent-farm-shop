# 센트팜 자사몰 작업 이어가기

최신 검토본은 네이버 브랜드스토어의 구성을 참고한 H안입니다. 상단 프로모션 배너는 영상과 이미지를 표시하고, 한국어와 영어를 전환할 수 있습니다. 하단에는 베스트셀러 4개, 센트팜 스토리 2개, 상품 링크를 연결한 유튜브 쇼츠 3개가 있습니다.

## 사무실에서 열기

1. GitHub에서 `scentfarm-office-handoff.zip`을 내려받고 압축을 풉니다.
2. `outputs/scentfarm-h-content-review.html`을 브라우저로 열면 최신 검토본을 볼 수 있습니다. 하단으로 이동하면 베스트셀러, 스토리, 쇼츠가 있습니다.
3. 페이지 안에서 쇼츠 재생까지 확인하려면 압축을 푼 폴더에서 터미널을 열고 아래 명령을 실행한 뒤 [최신 시안의 하단 콘텐츠](http://127.0.0.1:8767/scentfarm-h-content-review.html#sf-journal)를 엽니다. 인터넷 연결과 Python이 필요합니다.

```powershell
python -m http.server 8767 --bind 127.0.0.1 --directory outputs
```

## 수정할 파일

| 항목 | 파일 |
| --- | --- |
| 배너 구성 | `work/scentfarm-h-review/hero.html` |
| 샘플 배너 영상 | `work/scentfarm-hero-sample.webm` |
| 영상 교체 도구와 한·영 전환 | `work/scentfarm-h-review/review.js` |
| 베스트셀러, 상품 분류, 쇼츠 연결 | `work/scentfarm-h-review/build.py`, `work/scentfarm-h-review/data.js` |
| 하단 스토리와 숏폼 영역 | `work/scentfarm-h-review/journal.html`, `journal.css`, `journal.js` |
| 원본 H안의 화면과 스타일 | `work/scentfarm-h-review/source.html`, `sf.css`, `sf.js` |

수정한 뒤 압축을 푼 폴더에서 아래 명령으로 최신 검토본을 다시 만들 수 있습니다. Python 3.9 이상에서 추가 패키지 없이 실행됩니다.

```powershell
python work/scentfarm-h-review/build.py --journal
```

## 이어서 확인할 작업

- 현재 배너에는 샘플 영상이 들어 있습니다. 검토본 아래의 **영상 파일 선택**으로 MP4나 WebM을 바꿔볼 수 있습니다. 화면에서 고른 파일은 해당 탭에서만 적용됩니다.
- 하모니 에어쉘터 10.0, 크리스탈 캠핑 랜턴, 산타카 차량 장식 쇼츠가 각각 카페24 상품 179, 178, 211에 연결돼 있습니다.
- 인스타그램은 공개 릴스 링크를 입력해 표시 여부를 확인하는 단계입니다. 센트팜 릴스 선정과 실사용 연동은 남아 있습니다.
- 이 브랜치는 디자인 검토용입니다. 카페24 적용은 시안 확인 후 별도 단계로 진행합니다. 기존 클로드 작업은 저장소의 `main`과 `cafe24-skin4-apply`에서 확인할 수 있습니다.
- `outputs`의 다른 HTML은 앞서 검토했던 브랜드스토어형 시안과 크리스마스 시안입니다.
