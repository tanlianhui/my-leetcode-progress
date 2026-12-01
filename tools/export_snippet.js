// Export every solved LeetCode problem with its latest accepted submission.
// Run in the DevTools console while logged in on https://leetcode.com/.
// Saves leetcode-export.json; move it to data/ and run:
//   python tools/build_from_export.py data/leetcode-export.json

(async () => {
  const csrf = (document.cookie.match(/csrftoken=([^;]+)/) || [])[1] || "";
  const gql = async (query, variables = {}) => {
    const r = await fetch("/graphql/", {
      method: "POST",
      headers: { "Content-Type": "application/json", "x-csrftoken": csrf },
      body: JSON.stringify({ query, variables }),
    });
    return r.json();
  };
  const sleep = (ms) => new Promise((r) => setTimeout(r, ms));

  const solvedQ = `query p($filters: UserProgressQuestionListInput) { userProgressQuestionList(filters: $filters) {
    totalNum questions { frontendId title titleSlug difficulty numSubmitted topicTags { name } } } }`;
  const listQ = `query l($questionSlug: String!, $offset: Int!, $limit: Int!, $status: Int) {
    questionSubmissionList(questionSlug: $questionSlug, offset: $offset, limit: $limit, status: $status) {
      submissions { id timestamp } } }`;
  const detQ = `query d($submissionId: Int!) { submissionDetails(submissionId: $submissionId) {
    runtimeDisplay runtimePercentile memoryDisplay memoryPercentile code timestamp lang { name verboseName } } }`;

  const solved = [];
  let skip = 0, total = 0;
  do {
    const j = await gql(solvedQ, { filters: { skip, limit: 50, questionStatus: "SOLVED" } });
    const d = j.data.userProgressQuestionList;
    total = d.totalNum; solved.push(...d.questions); skip += 50;
    await sleep(400);
  } while (skip < total);

  const out = [];
  for (const q of solved) {
    const l = await gql(listQ, { questionSlug: q.titleSlug, offset: 0, limit: 20, status: 10 });
    const subs = l?.data?.questionSubmissionList?.submissions || [];
    if (!subs.length) continue;
    const latest = subs.reduce((a, b) => (+b.timestamp > +a.timestamp ? b : a));
    await sleep(350);
    const det = (await gql(detQ, { submissionId: +latest.id }))?.data?.submissionDetails;
    if (det) out.push({
      id: q.frontendId, title: q.title, slug: q.titleSlug, difficulty: q.difficulty,
      topics: q.topicTags.map((t) => t.name), numSubmitted: q.numSubmitted,
      lang: det.lang.name, langName: det.lang.verboseName,
      runtime: det.runtimeDisplay, runtimePercentile: det.runtimePercentile,
      memory: det.memoryDisplay, memoryPercentile: det.memoryPercentile,
      timestamp: det.timestamp, code: det.code,
    });
    console.log(`${out.length}/${solved.length} ${q.titleSlug}`);
    await sleep(350);
  }

  const a = document.createElement("a");
  a.href = URL.createObjectURL(new Blob([JSON.stringify(out, null, 1)], { type: "application/json" }));
  a.download = "leetcode-export.json";
  a.click();
})();
