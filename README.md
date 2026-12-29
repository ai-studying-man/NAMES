# NAMEs | 개인 명함집

## 휴대폰에서 쓰기
1. public 폴더 내용 전체를 본인이 관리하는 전용 HTTPS 정적 사이트에 올립니다. Vercel은 저장소 루트를 유지하고 Framework Preset은 Other, 빌드 없이 정적 파일을 제공합니다. server.py와 개인 사진은 올리지 않습니다. 파일을 직접 열면 OCR과 설치가 제한됩니다.
2. 휴대폰 Chrome에서 해당 주소에 접속하고 첫 다운로드가 끝난 뒤 ‘홈 화면 바로가기 추가’를 누릅니다. 자동 설치 창이 없으면 브라우저 메뉴를 사용합니다. 이후 홈 화면 아이콘으로 열고 사용합니다.
3. 명함 추가 → 촬영 또는 앨범 → 인식 결과 대조 → 카테고리 선택 → 명함 저장. 인식 오류가 있으면 직접 수정하세요. 메모는 직접 입력합니다. 보관 사진은 긴 변 최대 960px JPEG입니다.
4. 번호를 누르면 전화 앱이 열립니다. 연락처 저장 → 다운로드된 VCF 열기 → 휴대전화 또는 Google 계정 선택. 기기마다 가져오기 절차가 다릅니다. Google 동기화를 원치 않으면 기기 저장을 선택하세요. 파일에는 주소와 메모도 포함됩니다.
5. 저장소는 해당 주소와 브라우저의 IndexedDB입니다. 서버 전송이나 자체 백업이 없습니다. 사이트 데이터 삭제, 저장 공간 부족, 주소 변경 시 유실 또는 접근 불가가 생길 수 있습니다. 별도 잠금이나 암호화는 없습니다. 한 번에 한 창에서 사용하세요. 기기의 사진 자동 백업과 다운로드 폴더는 별도 관리하세요. 업데이트 배포 시 sw.js 캐시 버전을 바꾸세요.

## 선택 사항 · 같은 기기에서만 Flask 실행
Python 환경에서 pip install -r requirements.txt 후 python server.py 실행. 같은 기기의 http://127.0.0.1:8765/ 로 열면 홈 디렉터리의 .names.sqlite3 파일을 사용합니다. 서버를 계속 켜 두어야 합니다. PC에서 실행하면 PC에 저장됩니다. 외부 노출 금지. 일반 웹앱과 데이터가 분리됩니다.
GET/PUT /api/state 로 카테고리와 명함, JPEG data URL을 일괄 조회·저장하며 GET /api/image/<숫자 ID> 로 개별 이미지 조회가 가능합니다. 개인 소규모용으로 모든 데이터를 한 번에 읽고 씁니다.

OCR 구성품은 Tesseract.js 5, tesseract.js-core 및 tessdata kor/eng best_int (Apache 2.0)입니다. 외부 CDN을 사용하지 않습니다.

## 모바일 회귀 테스트
Python 환경에서 pip install playwright 후 playwright install chromium 실행.
저장소 루트에서 python -m http.server 8999 --bind 127.0.0.1 -d public 실행 후 다른 터미널에서 python tests/mobile.py 로 확인합니다.
