import React, { useMemo, useState } from "react";
import { createRoot } from "react-dom/client";
import { Activity, AlertTriangle, Brain, GitBranch, Network, Radio, ShieldCheck, Zap } from "lucide-react";
import "./index.css";

const scenarios = {
  infrastructure: { label: "Critical infrastructure issue", severity: 88, ambiguity: 42, urgency: 82 },
  policy: { label: "Policy risk", severity: 68, ambiguity: 76, urgency: 56 },
  anomaly: { label: "Operational anomaly", severity: 62, ambiguity: 70, urgency: 64 },
  safety: { label: "Safety issue", severity: 94, ambiguity: 32, urgency: 92 },
  market: { label: "Market change", severity: 58, ambiguity: 82, urgency: 48 },
  drift: { label: "AI model drift", severity: 77, ambiguity: 66, urgency: 72 },
};

const defaultParams = {
  hierarchyDepth: 62,
  psychologicalSafety: 45,
  reportingPressure: 68,
  coordinationComplexity: 72,
  aiAssistance: 38,
  organizationalTrust: 52,
  bureaucraticFriction: 64,
  signalNoiseRatio: 58,
};

const nodes = [
  { id: "field", label: "Field Ops", x: 8, y: 56, icon: Radio },
  { id: "team", label: "Team Lead", x: 25, y: 38, icon: Network },
  { id: "middle", label: "Middle Mgmt", x: 44, y: 52, icon: GitBranch },
  { id: "ops", label: "Ops / Policy", x: 63, y: 34, icon: Activity },
  { id: "ai", label: "AI Insight", x: 63, y: 70, icon: Brain },
  { id: "exec", label: "Leadership", x: 84, y: 50, icon: ShieldCheck },
];

function clamp(n, min = 0, max = 100) { return Math.max(min, Math.min(max, n)); }

function simulate(params, scenarioKey) {
  const s = scenarios[scenarioKey];
  const { hierarchyDepth: hierarchy, psychologicalSafety: safety, reportingPressure: pressure, coordinationComplexity: complexity, aiAssistance: ai, organizationalTrust: trust, bureaucraticFriction: friction, signalNoiseRatio: noise } = params;
  const baseSignal = clamp((s.severity * 0.45) + (s.urgency * 0.35) + ((100 - s.ambiguity) * 0.2));
  const distortionRisk = clamp((pressure * 0.25) + (hierarchy * 0.2) + (friction * 0.2) + (noise * 0.2) + (complexity * 0.15) - (trust * 0.18) - (safety * 0.18) - (ai * 0.12));
  const signalSurvival = clamp(baseSignal - distortionRisk * 0.45 + safety * 0.18 + trust * 0.15 + ai * 0.2);
  const decisionLatency = clamp(20 + hierarchy * 0.22 + friction * 0.28 + complexity * 0.24 + s.ambiguity * 0.18 - ai * 0.22 - trust * 0.12, 5, 100);
  const escalationAccuracy = clamp(signalSurvival * 0.62 + safety * 0.16 + trust * 0.14 + ai * 0.18 - pressure * 0.16);
  const coordinationCost = clamp(18 + complexity * 0.32 + hierarchy * 0.2 + friction * 0.24 + noise * 0.16 - trust * 0.12 - ai * 0.12);
  const visibilityGap = clamp(100 - signalSurvival + decisionLatency * 0.25 + pressure * 0.12);
  const executionDrift = clamp((100 - escalationAccuracy) * 0.45 + decisionLatency * 0.25 + coordinationCost * 0.2 + s.urgency * 0.1);
  const fragility = clamp(visibilityGap * 0.32 + executionDrift * 0.28 + coordinationCost * 0.22 + distortionRisk * 0.18);
  const steps = [
    { id: "field", health: clamp(baseSignal - noise * 0.12), reason: "Initial signal detected at operational edge." },
    { id: "team", health: clamp(signalSurvival + safety * 0.08 - pressure * 0.08), reason: "Team interpretation depends on safety and reporting incentives." },
    { id: "middle", health: clamp(signalSurvival - hierarchy * 0.18 - pressure * 0.12), reason: "Middle layer is where signals often soften, slow, or die." },
    { id: "ops", health: clamp(signalSurvival - complexity * 0.12 - friction * 0.12 + trust * 0.08), reason: "Coordination layer translates signal into action options." },
    { id: "ai", health: clamp(signalSurvival + ai * 0.22 - noise * 0.1), reason: "AI layer improves pattern detection, but does not replace judgment." },
    { id: "exec", health: clamp(escalationAccuracy - decisionLatency * 0.16), reason: "Leadership receives the signal after filtering, delay, and interpretation." },
  ];
  const weakest = steps.reduce((a, b) => a.health < b.health ? a : b);
  return { baseSignal, distortionRisk, signalSurvival, decisionLatency, escalationAccuracy, coordinationCost, visibilityGap, executionDrift, fragility, steps, weakest };
}

function MetricCard({ title, value, caption }) {
  return <div className="rounded-2xl bg-white p-4 shadow-soft border border-slate-100"><div className="text-xs uppercase tracking-wide text-slate-500">{title}</div><div className="mt-2 text-3xl font-semibold text-slate-950">{Math.round(value)}</div><div className="mt-2 h-2 rounded-full bg-slate-100 overflow-hidden"><div className="h-full bg-slate-900 rounded-full" style={{width:`${value}%`}} /></div><p className="mt-2 text-sm text-slate-600">{caption}</p></div>
}

function Slider({ label, value, onChange, low, high }) {
  return <div className="rounded-xl bg-white p-4 border border-slate-100"><div className="flex justify-between gap-4"><span className="font-medium text-slate-800">{label}</span><span className="text-slate-500">{value}</span></div><input className="mt-3" type="range" min="0" max="100" value={value} onChange={e=>onChange(Number(e.target.value))}/><div className="mt-1 flex justify-between text-xs text-slate-400"><span>{low}</span><span>{high}</span></div></div>
}

function Graph({ result }) {
  return <div className="relative h-[420px] rounded-3xl bg-gradient-to-br from-slate-950 to-slate-800 shadow-soft overflow-hidden border border-slate-800"><svg className="absolute inset-0 w-full h-full">{[[0,1],[1,2],[2,3],[2,4],[3,5],[4,5]].map(([a,b],i)=>{ const na=nodes[a], nb=nodes[b]; const avg=(result.steps[a].health+result.steps[b].health)/2; return <line key={i} x1={`${na.x}%`} y1={`${na.y}%`} x2={`${nb.x}%`} y2={`${nb.y}%`} stroke="rgba(255,255,255,.35)" strokeWidth={Math.max(2, avg/18)} strokeDasharray={avg<45 ? "8 8" : "0"}/>; })}</svg>{nodes.map((n,i)=>{ const Icon=n.icon; const h=result.steps[i].health; const risk = h < 45 ? "border-red-300 bg-red-50 text-red-950" : h < 65 ? "border-amber-200 bg-amber-50 text-amber-950" : "border-emerald-200 bg-emerald-50 text-emerald-950"; return <div key={n.id} className={`absolute -translate-x-1/2 -translate-y-1/2 rounded-2xl border p-3 w-32 shadow-soft ${risk}`} style={{left:`${n.x}%`, top:`${n.y}%`}}><div className="flex items-center gap-2"><Icon size={16}/><span className="text-sm font-semibold">{n.label}</span></div><div className="mt-2 text-xs">signal: {Math.round(h)}%</div></div> })}<div className="absolute bottom-4 left-4 right-4 rounded-2xl bg-white/10 backdrop-blur p-4 text-white border border-white/10"><div className="flex items-center gap-2 font-semibold"><AlertTriangle size={18}/> Signal Death Map</div><p className="mt-1 text-sm text-slate-200">Weakest point: <b>{nodes.find(n=>n.id===result.weakest.id)?.label}</b> — {result.weakest.reason}</p></div></div>
}

function App() {
  const [params, setParams] = useState(defaultParams);
  const [scenario, setScenario] = useState("infrastructure");
  const result = useMemo(()=>simulate(params, scenario), [params, scenario]);
  const update = (key, value) => setParams(p=>({...p,[key]:value}));
  const interpretation = result.fragility > 70 ? "High fragility: the organization is likely to detect consequences late, after the signal has already degraded across hierarchy and coordination layers." : result.fragility > 45 ? "Moderate fragility: signals survive, but decision latency and coordination cost still create a visibility gap." : "Low fragility: trust, safety, and augmentation preserve signal quality before execution drift becomes severe.";
  return <main className="min-h-screen p-5 md:p-8"><section className="mx-auto max-w-7xl"><div className="rounded-3xl bg-white shadow-soft border border-slate-100 p-6 md:p-8"><div className="flex flex-col md:flex-row md:items-center md:justify-between gap-6"><div><div className="inline-flex items-center gap-2 rounded-full bg-slate-100 px-3 py-1 text-sm text-slate-600"><Zap size={16}/> Systems Lab Prototype</div><h1 className="mt-4 text-3xl md:text-5xl font-bold tracking-tight text-slate-950">Information Flow Simulator</h1><p className="mt-4 max-w-3xl text-slate-600 text-lg">Simulate how information moves, degrades, delays, escalates, or disappears inside complex organizations.</p></div><div className="rounded-2xl bg-slate-950 p-5 text-white min-w-[240px]"><div className="text-sm text-slate-300">Organizational Fragility Index</div><div className="mt-2 text-5xl font-bold">{Math.round(result.fragility)}</div><div className="mt-2 text-sm text-slate-300">Lower is better</div></div></div></div><div className="mt-6 grid grid-cols-1 lg:grid-cols-[380px_1fr] gap-6"><aside className="space-y-4"><div className="rounded-2xl bg-white p-4 shadow-soft border border-slate-100"><label className="text-sm font-semibold text-slate-700">Scenario</label><select className="mt-2 w-full rounded-xl border border-slate-200 p-3 bg-white" value={scenario} onChange={e=>setScenario(e.target.value)}>{Object.entries(scenarios).map(([k,v])=><option key={k} value={k}>{v.label}</option>)}</select></div><Slider label="Hierarchy Depth" value={params.hierarchyDepth} onChange={v=>update('hierarchyDepth',v)} low="flat" high="deep" /><Slider label="Psychological Safety" value={params.psychologicalSafety} onChange={v=>update('psychologicalSafety',v)} low="low" high="high" /><Slider label="Reporting Pressure" value={params.reportingPressure} onChange={v=>update('reportingPressure',v)} low="low" high="high" /><Slider label="Coordination Complexity" value={params.coordinationComplexity} onChange={v=>update('coordinationComplexity',v)} low="simple" high="complex" /><Slider label="AI Assistance Level" value={params.aiAssistance} onChange={v=>update('aiAssistance',v)} low="none" high="strong" /><Slider label="Organizational Trust" value={params.organizationalTrust} onChange={v=>update('organizationalTrust',v)} low="low" high="high" /><Slider label="Bureaucratic Friction" value={params.bureaucraticFriction} onChange={v=>update('bureaucraticFriction',v)} low="low" high="high" /><Slider label="Signal Noise Ratio" value={params.signalNoiseRatio} onChange={v=>update('signalNoiseRatio',v)} low="clear" high="noisy" /></aside><section className="space-y-6"><Graph result={result}/><div className="grid grid-cols-1 md:grid-cols-3 gap-4"><MetricCard title="Decision Latency" value={result.decisionLatency} caption="How late leadership receives actionable information." /><MetricCard title="Signal Survival" value={result.signalSurvival} caption="How much signal remains after filtering and delay." /><MetricCard title="Escalation Accuracy" value={result.escalationAccuracy} caption="How accurately the issue reaches decision-makers." /><MetricCard title="Coordination Cost" value={result.coordinationCost} caption="Effort needed to turn signal into aligned action." /><MetricCard title="Execution Drift" value={result.executionDrift} caption="Risk that action diverges from system reality." /><MetricCard title="Visibility Gap" value={result.visibilityGap} caption="Difference between actual risk and visible risk." /></div><div className="rounded-3xl bg-white p-6 shadow-soft border border-slate-100"><div className="flex items-center gap-2 text-lg font-semibold"><Brain size={20}/> Interpretation</div><p className="mt-3 text-slate-700 text-lg">{interpretation}</p><div className="mt-4 rounded-2xl bg-slate-50 p-4 text-slate-700"><b>Systems framing:</b> Better outcomes do not come only from faster tools. They come from preserving signal quality across trust, hierarchy, incentives, coordination, and decision boundaries.</div></div></section></div></section></main>
}

createRoot(document.getElementById("root")).render(<App />);
