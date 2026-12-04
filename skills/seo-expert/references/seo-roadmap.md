# Phased SEO roadmap

This file sets the order, gates and deliverables for a project run in phases. The checks are in the linked references. Write the report in French, using the [report template](../assets/report-template.md).

## Rules

- **Audit first.** Each phase starts from dated evidence. A fix is a separate step that needs its own approval.
- **One phase at a time.** Run the phase the user requested, or else the first phase not yet passed. Report the gate result, propose the next phase, then stop. Starting another phase, deploying, or submitting to Search Console each needs explicit approval, because each changes what search engines see.
- **Stop on failure.** A P0 or a regression gives NO-GO. Missing evidence gives NO-GO only when the phase's own gate depends on it. Name the check to resume, then stop.
- **Gates.** A gate gives GO only when its criterion is met, with evidence. Otherwise it gives NO-GO, or NON VÉRIFIÉ when the evidence is missing.
- **Measure.** Each deliverable has a baseline, a criterion and a date for measuring.

## Adapt the order

The default priorities are a starting point. First establish the site type, its markets, the access available and the user's goal, then reorder from the evidence:

- Phases 01 to 03 come first. Ranking, content and links cannot help pages that are not crawled or indexed. If dated evidence already shows a phase passing, mark it PASS and cite that evidence.
- Raise any phase to P0 when its evidence shows a blocker, such as a manual action, a security issue, pages removed from the index, widespread 5xx errors or a migration underway.
- Mark a phase N/A, with the reason, when it does not apply. For example, phase 06 does not apply to a business with no premises and no service area.
- Set each phase's priority from the evidence available, whatever its source. Without field data, lab measurements whose conditions are recorded can justify a priority in phase 07. Report them as lab results, and plan the field measurement.
- Add the reference for the site type: [e-commerce and news](ecommerce-news.md), or [international](local-international.md).

## Phases

**01 Technical audit and production/development gap (P0).**
- Objective: show how search engines reach production, and what differs between environments.
- Needs: the production URL, the build configuration or a staging environment, and a sample chosen with the [checklist](audit-checklist.md).
- Checks: [crawling](technical-seo.md) and [rendering](javascript-seo.md).
- Compare production with staging:
  - robots.txt;
  - the `noindex` meta tag and the `X-Robots-Tag` header;
  - the canonical and sitemap host;
  - redirects and HTTPS;
  - environment variables that generate SEO tags;
  - authentication on non-public environments.
- Tools: an HTTP client, the source code, an authorized crawler and [URL Inspection](https://support.google.com/webmasters/answer/9012289).
- Deliverable: a table of differences, plus the audit report.
- Gate: GO when production is crawlable and indexable on the sample and no staging setting has reached production.

**02 Technical fixes (P0).**
- Needs: the phase 01 report, approval for each fix, and a test environment.
- Checks: an acceptance test before and after each fix, plus regressions on a comparable page ([indexing](indexing-playbook.md)).
- Deliverable: the fixes, with before and after results. Deployment is approved separately.
- Gate: NO-GO on any regression or failed test.

**03 Search Console and indexing (P0).**
- Needs: owner access, or exports from the owner.
- Checks: [Search Console](search-console-monitoring.md), sitemap, page indexing, manual actions and security issues.
- Deliverable: a dated baseline of indexing and performance.
- Gate: GO when no manual action or security issue is outstanding and no strategic page is excluded for an unknown reason. Without access, the phase is NON VÉRIFIÉ: report it as a limit. It blocks later phases only if other evidence points to an indexing problem.

**04 Keyword research and competitor analysis (P1).**
- Needs: the markets, the languages, and Search Console data if any.
- Checks: [keyword research](keyword-research.md). Observe competitors manually, without unauthorized automated queries.
- Deliverable: a map from intent to page, with cannibalization and gaps.
- Gate: GO when each strategic page has one primary intent.

**05 On-page SEO and internal linking (P1).**
- Needs: the phase 04 map.
- Checks: [page checks](on-page-seo.md), links in the crawlable HTML, and the click depth of business pages, measured with an authorized crawler.
- Deliverable: changes per template, each with an acceptance test.
- Gate: GO when no strategic page in the sample is orphaned and no title or H1 is duplicated across it.

**06 Local SEO and Google Business Profile (P1, or N/A).**
- Needs: a real business that receives customers or serves an area, plus access to the listing or its public data.
- Checks: [local](local-international.md), including the [Business Profile guidelines](https://support.google.com/business/answer/3038177).
- Deliverable: a consistency table of name, address, phone number, hours and services between the site and the listing.
- Gate: GO when the listing matches the site. NO-GO on any guideline violation, such as a keyword-stuffed name, a fake address or incentivized reviews ([contribution policy](https://support.google.com/contributionpolicy/answer/7400114)).

**07 Performance and Core Web Vitals (P1).**
- Needs: field data (CrUX or the site's own), or a lab measurement whose protocol is stated.
- Checks: [rendering and performance](performance-rendering.md).
- Tools: [PageSpeed Insights](https://pagespeed.web.dev/), the Search Console Core Web Vitals report, and Lighthouse with its conditions noted.
- Deliverable: a diagnosis per template and a field-measurement plan, since CrUX covers 28 days.
- Gate: GO when the lab regression test passes under the recorded protocol and a field check is scheduled. Confirm with field data after 28 days.

**08 Editorial strategy and topical authority (P2).**
- Needs: phases 04 and 05, plus editorial capacity and real expertise.
- Checks: [content strategy](content-strategy.md), and the [spam policies](spam-policies.md) for content at scale.
- Deliverable: topic clusters, briefs, and a pilot on a sample before any series.
- Gate: NO-GO when the pages in a series add nothing specific.

**09 AI search visibility and link building (P2).**
- Needs: phases 01 to 03 passed, or accepted as NON VÉRIFIÉ, and content worth citing.
- Checks:
  - [AI features](ai-features.md): no special markup exists, and being shown or cited is never guaranteed.
  - [Links](off-page-seo.md) and the [spam policies](spam-policies.md): no link bought, exchanged or placed for ranking without the appropriate `rel`.
- Deliverable: a plan to earn links from real assets (data, tools, expertise), with labeled samples of link exports.
- Gate: NO-GO on any manipulation of links or AI answers.
