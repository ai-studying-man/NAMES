const fs = require("node:fs"),
  assert = require("node:assert/strict");
const html = fs.readFileSync("public/index.html", "utf8");
const identity = Function(
  html.slice(
    html.indexOf("function identity("),
    html.indexOf("function parse(t)"),
  ) + ";return identity",
)();
const cases = [
  ["네이버\n윤서현 000560\nSMH Yoon Seohyun", "윤서현", "네이버"],
  ["네이버\n윤서현 000560", "윤서현", "네이버"],
  [
    "한국국방연구원\n김 민 수 책임연구원\n전력분석팀",
    "김민수",
    "한국국방연구원",
  ],
  ["한화시스템 전략기획팀\n수석매니저 박지훈", "박지훈", "한화시스템"],
  ["서울특별시청\n이 수 진 | 주무관", "이수진", "서울특별시청"],
  ["국방기술품질원\n품질관리팀 최영호 선임연구원", "최영호", "국방기술품질원"],
  ["네이버\n윤서현 Yoon Seohyun\n서비스개발팀", "윤서현", "네이버"],
  ["방위사업청\n소령 김 민 지\n전술통신팀", "김민지", "방위사업청"],
  ["한국전력공사\n오지훈 부장", "오지훈", "한국전력공사"],
  ["국방과학연구소\n김진우 선임연구원", "김진우", "국방과학연구소"],
  ["한국산업기술연구원\n개발팀", "", "한국산업기술연구원"],
  ["국방부\n주무관 홍길동", "홍길동", "국방부"],
  ["(주)새봄\n박 민 지 대리", "박민지", "㈜새봄"],
];
for (const [t, n, o] of cases) {
  const { result: r } = identity(t);
  assert.deepEqual([r[0], r[2]], [n, o], t);
}
