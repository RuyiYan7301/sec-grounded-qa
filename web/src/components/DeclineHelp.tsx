import { ArrowRight } from "lucide-react";
import type { Meta } from "../types";
import { detect } from "./DemoMiss";
import { Card, Group, Row } from "./ui";

/** Words that carry no topic, removed before the rest of a declined question is reused as a text-search topic. */
const STOP = new Set(("a an the of in on for to and or vs versus by with from at as is are was were be been do does did " +
  "have has had any some how much many what which who whom when where why will would should could can may might " +
  "i we you me my our your it its this that these those there their they them about over per than more most less " +
  "fiscal year years fy quarter q1 q2 q3 q4 company companies stock share shares tell show give get number figure " +
  "much total good bad buy sell hold invest investment investing worth safe right now next coming forecast predict " +
  "keep continue grow growing rise fall increase decrease").split(" "));

/** The question with company names, years and stop words removed, if anything is left (at most four words). */
export function topic(q: string, meta: Meta) {
  let s = ` ${q.replace(/’/g, "'")} `;
  for (const c of meta.companies) {
    s = s.replace(new RegExp(`\\b(?:${c.name}|${c.ticker})\\b`, "gi"), " ");
  }
  const words = (s.match(/[A-Za-z][A-Za-z0-9&-]*/g) ?? [])
    .filter((w) => !STOP.has(w.toLowerCase()) && !/^'?s$/i.test(w) && !/^20\d\d$/.test(w));
  return words.slice(0, 4).join(" ");
}

/** Up to three questions this system can answer, built from what the declined question mentions. */
export function suggestions(q: string, meta: Meta) {
  const { companies, metric, fy } = detect(q, meta);
  const c = companies[0] ?? meta.companies[0];
  if (!c) return [];
  const other = companies[1] ?? meta.companies.find((x) => x.ticker !== c.ticker);
  const m = meta.metrics.find((x) => x.id === metric);
  const metricName = (m?.name ?? "total revenue").toLowerCase();
  const year = (fy ?? "FY2025").replace("FY", "");
  const t = topic(q, meta);
  const out = [
    `What was ${c.name}'s ${metricName} in fiscal ${year}?`,
    `What does ${c.name}'s 10-K say about ${t && companies.length ? t : "its main risks"}?`,
  ];
  if (other) out.push(`Compare ${c.name} and ${other.name} on ${metricName} for fiscal ${year}.`);
  return out;
}

export function DeclineHelp({ question, meta, onAsk }: { question: string; meta: Meta; onAsk: (q: string) => void }) {
  const items = suggestions(question, meta);
  const years = meta.years;
  const span = years.length ? `${years[0].replace("FY", "fiscal ")} to ${years[years.length - 1].replace("FY", "")}` : "the covered years";
  return (
    <div className="space-y-6">
      <Card className="px-6 py-5">
        <div className="t-headline">What this assistant can answer</div>
        <ul className="t-callout mt-2 list-disc space-y-1 pl-5">
          <li>
            Reported figures for {meta.companies.map((x) => x.name).join(", ")}, {span}: {meta.metrics.length} metrics such as
            revenue, net income, operating income and R&amp;D, plus changes and comparisons between them.
          </li>
          <li>What the 10-K text says, from the risk factors (Item 1A) and management's discussion (Item 7), with citations.</li>
          <li className="text-muted">
            Not covered: figures the filings do not tag (for example sales of a single product line), quarters, other companies,
            investment advice and forecasts.
          </li>
        </ul>
      </Card>
      {items.length > 0 && (
        <Group title="Try one of these instead">
          {items.map((s) => (
            <Row key={s} onClick={() => onAsk(s)} className="group">
              <div className="flex items-center gap-3 px-4 py-3">
                <span className="t-callout min-w-0 flex-1">{s}</span>
                <ArrowRight className="size-4 shrink-0 text-subtle transition group-hover:translate-x-0.5" strokeWidth={2.2} />
              </div>
            </Row>
          ))}
        </Group>
      )}
    </div>
  );
}
