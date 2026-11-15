import { useEffect, useState, type FormEvent } from "react";
import { ArrowDownToLine, ArrowRight, FileCode2, FlaskConical, History, Play, ShieldCheck, Upload } from "lucide-react";
import { Button } from "../components/ui/button";
import { useI18n } from "../i18n";
import "../local-workflow.css";

const base = "/api/v1/local-workflow";
const product = "/api/v1/solo-product";
type Parameters = { molecular_weight_max: number; logp_max: number; tpsa_max: number };
type Compound = { compound_id: string; canonical_smiles: string; molecular_weight: number; logp: number; tpsa: number; selected: boolean };
type Job = { created_utc: string; job_id: string; state: string; revision: number; attempt: number; error: string | null; spec: { mode: string; goal: string; csv_text: string; parameters: Parameters; source?: { name?: string; status: string } }; parameters: Parameters | null; result: { counts: Record<string, number>; new_model_calls: number } | null; provider_calls: { call_id: string; status: string; tokens?: number }[]; events?: { revision: number; state?: string; changes?: { state?: string }; detail: string; utc: string }[]; data?: { compounds: Compound[]; rdkit_version: string } };
type Runtime = { model_session_authorized: boolean };
type ModelSession = { session_id: string; state: string; available: boolean; expires_epoch: number; attempts: number; max_calls: number };
type ModelRuntime = { sessions: ModelSession[]; total_attempts: number };
const terminal = (state: string) => ["COMPLETED", "FAILED", "CANCELLED", "INTERRUPTED", "ABSTAINED"].includes(state);
async function request<T>(path: string, body?: unknown, prefix = base): Promise<T> {
  const response = await fetch(prefix + path, body === undefined ? {} : { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(body) });
  if (!response.ok) { const detail = await response.json().catch(() => ({})); throw new Error(typeof detail.detail === "string" ? detail.detail : `Request failed (${response.status})`); }
  return response.json() as Promise<T>;
}

export default function LocalWorkflow() {
  const { locale } = useI18n();
  const l = (en: string, th: string) => locale === "th" ? th : en;
  const [csv, setCsv] = useState(""), [goal, setGoal] = useState("MW ≤ 500 g/mol, LogP ≤ 5, TPSA ≤ 140 Å²");
  const [limits, setLimits] = useState<Parameters>({ molecular_weight_max: 500, logp_max: 5, tpsa_max: 140 });
  const [mode, setMode] = useState("deterministic"), [runtime, setRuntime] = useState<Runtime | null>(null);
  const [job, setJob] = useState<Job | null>(null), [saved, setSaved] = useState<Job[]>([]), [error, setError] = useState("");
  const [busy, setBusy] = useState(false), [query, setQuery] = useState(""), [selected, setSelected] = useState(0);
  const [model, setModel] = useState<ModelRuntime | null>(null), [modelBusy, setModelBusy] = useState(false);
  const [sourceName, setSourceName] = useState(""), [clarification, setClarification] = useState("");
  const [copies, setCopies] = useState<{ workspace_id: string; jobs: number }[]>([]), [workspace, setWorkspace] = useState("");
  const viewBase = workspace ? `${product}/restores/${workspace}` : base;
  const [restoreBusy, setRestoreBusy] = useState(false);
  const [refreshGeneration, setRefreshGeneration] = useState(0);
  async function chooseWorkspace(identity: string) {
    setWorkspace(identity); setJob(null); setError("");
    try { setSaved((await request<{ items: Job[] }>("/jobs", undefined, identity ? `${product}/restores/${identity}` : base)).items); }
    catch (e) { setError((e as Error).message); }
  }
  async function restoreFile(file?: File) {
    if (!file) return;
    if (file.size > 32 * 1024 ** 2) { setError(l("Choose a backup smaller than 32 MiB.", "เลือกไฟล์สำรองที่มีขนาดไม่เกิน 32 MiB")); return; }
    setRestoreBusy(true); setError("");
    try {
      const response = await fetch(`${product}/restores`, { method: "POST", headers: { "Content-Type": "application/zip" }, body: file });
      const result = await response.json();
      if (!response.ok) throw new Error(result.detail ?? l("Backup could not be verified.", "ตรวจสอบไฟล์สำรองไม่สำเร็จ"));
      setCopies((await request<{ items: { workspace_id: string; jobs: number }[] }>("/restores", undefined, product)).items);
      await chooseWorkspace(result.workspace_id);
    } catch (e) { setError((e as Error).message); } finally { setRestoreBusy(false); }
  }
  function planSummary(parameters: Parameters) {
    return <dl className="workflow-plan-values"><div><dt>{l("Molecular weight", "น้ำหนักโมเลกุล")}</dt><dd>≤ {parameters.molecular_weight_max} <small>g/mol</small></dd></div><div><dt>{l("LogP · lipophilicity", "LogP · ความชอบไขมัน")}</dt><dd>≤ {parameters.logp_max}</dd></div><div><dt>{l("TPSA · polar surface", "TPSA · พื้นที่ผิวมีขั้ว")}</dt><dd>≤ {parameters.tpsa_max} <small>Å²</small></dd></div></dl>;
  }
  function friendlyError(message: string) {
    if (/connection lost|Failed to fetch|NetworkError/i.test(message)) return l("The local app stopped responding. Start it again, then choose Refresh saved state. Your completed work is saved.", "โปรแกรมบนเครื่องไม่ตอบสนอง โปรดเปิดโปรแกรมอีกครั้ง แล้วเลือกอ่านสถานะที่บันทึกใหม่ งานที่เสร็จแล้วถูกบันทึกไว้");
    if (/clarif|Specify|vague/i.test(message)) return l("Please provide a number and its unit before calculating.", "โปรดระบุตัวเลขและหน่วยก่อนคำนวณ");
    if (/CSV|column|MiB|row limit/i.test(message)) return l("Check the file: it needs compound_id and smiles columns, no more than 2,000 rows and a size below 1 MiB.", "ตรวจไฟล์: ต้องมีคอลัมน์ compound_id และ smiles ไม่เกิน 2,000 แถว และขนาดไม่เกิน 1 MiB");
    if (/artifact|evidence changed|identity/i.test(message)) return l("The saved result files changed. For your protection, this result cannot be downloaded. Your original record was kept.", "ไฟล์ผลลัพธ์เปลี่ยนไป จึงหยุดการดาวน์โหลดเพื่อป้องกันการใช้ผลที่ไม่ตรงกับหลักฐาน บันทึกเดิมยังอยู่");
    if (/capacity|32-job|32 analyses/i.test(message)) return l("This workspace is full. Back up your work and use a new workspace.", "พื้นที่งานนี้เต็มแล้ว โปรดสำรองงานและใช้พื้นที่งานใหม่");
    if (/model|runtime|session|provider|SSH|remote/i.test(message)) return l("The AI assistant needs attention. Stop its session, then start it again when ready. You can still use numerical filters.", "ผู้ช่วย AI ต้องตรวจสอบ โปรดหยุดรอบเดิมแล้วเริ่มใหม่เมื่อพร้อม ระหว่างนี้ใช้โหมดกำหนดตัวเลขได้");
    return l("This action could not be completed. Your saved work was kept. Check the file or refresh the saved state before trying again.", "ดำเนินการไม่สำเร็จ แต่งานที่บันทึกยังอยู่ โปรดตรวจไฟล์หรืออ่านสถานะที่บันทึกใหม่ก่อนลองอีกครั้ง");
  }
  const working = Boolean(!workspace && job && !terminal(job.state) && !["AWAITING_REVIEW", "NEEDS_CLARIFICATION"].includes(job.state));
  async function refreshRuntime() {
    const [legacy, current] = await Promise.all([request<Runtime>("/runtime"), request<ModelRuntime>("/runtime", undefined, product)]);
    setRuntime(legacy); setModel(current);
  }
  async function modelAction(action: string) {
    setModelBusy(true); setError("");
    try { await request(action, action === "/runtime/start" ? { seconds: 900, cpu_seconds: 1800, max_calls: 24 } : {}, product); await refreshRuntime(); }
    catch (e) { setError((e as Error).message); await refreshRuntime().catch(() => undefined); }
    finally { setModelBusy(false); }
  }
  async function loadSample(identity: string) {
    try {
      const response = await fetch(`${product}/samples/${identity}`);
      if (!response.ok) throw new Error("Real-source sample is unavailable");
      setCsv(await response.text()); setJob(null); setSourceName(`MoleculeNet HIV / NCI DTP · ${identity === "hiv50" ? 50 : "1,200"}`); setError("");
    } catch (e) { setError((e as Error).message); }
  }
  function editInput(update: () => void) { update(); setJob(null); setSelected(0); }
  useEffect(() => {
    let live = true;
    request<Runtime>("/runtime").then(v => { if (live) setRuntime(v); }).catch(e => { if (live) setError(String(e.message)); });
    request<{ items: Job[] }>("/jobs").then(v => { if (live) setSaved(v.items); }).catch(e => { if (live) setError(String(e.message)); });
    request<{ items: { workspace_id: string; jobs: number }[] }>("/restores", undefined, product).then(v => { if (live) setCopies(v.items); }).catch(() => undefined);
    request<ModelRuntime>("/runtime", undefined, product).then(v => { if (live) setModel(v); }).catch(e => { if (live) setError(String(e.message)); });
    fetch(`${product}/samples/hiv50`).then(async response => { if (!response.ok) throw new Error("Real-source sample is unavailable"); const text = await response.text(); if (live) { setCsv(text); setSourceName("MoleculeNet HIV / NCI DTP · 50"); } }).catch(e => { if (live) setError(String(e.message)); });
    return () => { live = false; };
  }, []);
  useEffect(() => {
    let live = true;
    const timer = setInterval(() => {
      Promise.all([request<Runtime>("/runtime"), request<ModelRuntime>("/runtime", undefined, product)]).then(([a, b]) => { if (live) { setRuntime(a); setModel(b); } }).catch(() => { if (live) { setRuntime({ model_session_authorized: false }); setModel(null); setError("Local app connection lost. Restart the app, then refresh saved state."); clearInterval(timer); } });
    }, 5000);
    return () => { live = false; clearInterval(timer); };
  }, [refreshGeneration]);
  useEffect(() => {
    if (!job || terminal(job.state) || ["AWAITING_REVIEW", "NEEDS_CLARIFICATION"].includes(job.state)) return;
    let live = true;
    const timer = setInterval(() => {
      request<Job>("/jobs/" + job.job_id).then(v => { if (live) { setJob(v); setSaved(old => [v, ...old.filter(s => s.job_id !== v.job_id)]); } }).catch(e => { if (live) { setError(String(e.message)); clearInterval(timer); } });
    }, 1200);
    return () => { live = false; clearInterval(timer); };
  }, [job]);
  async function start(event: FormEvent) {
    event.preventDefault(); setBusy(true); setError(""); setSelected(0);
    try { const row = await request<Job>("/jobs", { csv_text: csv, goal, mode, locale, parameters: limits, require_review: true }); setJob(row); setSaved(old => [row, ...old]); }
    catch (e) { setError((e as Error).message); } finally { setBusy(false); }
  }
  async function open(id: string) {
    setBusy(true); setError(""); setSelected(0);
    try { const row = await request<Job>("/jobs/" + id, undefined, viewBase); setJob(row); setCsv(row.spec.csv_text); setGoal(row.spec.goal); setLimits(row.spec.parameters); setMode(row.spec.mode); setSourceName(row.spec.source?.name ?? l("Saved input · source unverified", "ข้อมูลที่บันทึก · ยังไม่ยืนยันที่มา")); }
    catch (e) { setError((e as Error).message); } finally { setBusy(false); }
  }
  async function act(action: "cancel" | "resume" | "approve" | "clarify") {
    if (!job) return;
    setBusy(true); setError("");
    try { const row = await request<Job>(`/jobs/${job.job_id}/${action}`, { expected_revision: job.revision, ...(action === "clarify" ? { goal: clarification } : {}) }); setJob(row); setSaved(old => [row, ...old.filter(s => s.job_id !== row.job_id)]); }
    catch (e) { setError((e as Error).message); } finally { setBusy(false); }
  }
  async function upload(file?: File) {
    if (!file) return;
    if (file.size > 1024 ** 2) { setError(l("CSV exceeds 1 MiB.", "ไฟล์ CSV ใหญ่เกิน 1 MiB")); return; }
    setCsv(await file.text()); setJob(null); setSourceName(l("Uploaded input · source unverified", "ไฟล์นำเข้า · ยังไม่ยืนยันที่มา")); setError("");
  }
  const compounds = job?.data?.compounds ?? [], compound = compounds[selected], counts = job?.result?.counts;
  const states: Record<string, string> = { QUEUED: l("Queued", "รอประมวลผล"), VALIDATING: l("Checking input", "ตรวจข้อมูล"), PLANNING: l("Model planning", "โมเดลกำหนดเงื่อนไข"), COMPUTING: l("RDKit computing", "RDKit กำลังคำนวณ"), VERIFYING: l("Verifying artifacts", "ตรวจหลักฐานและไฟล์"), REPORTING: l("Preparing report", "เตรียมรายงาน"), COMPLETED: l("Completed", "เสร็จสมบูรณ์"), FAILED: l("Failed", "ไม่สำเร็จ"), CANCELLED: l("Cancelled", "ยกเลิกแล้ว"), CANCEL_REQUESTED: l("Cancelling", "กำลังยกเลิก"), INTERRUPTED: l("Interrupted", "งานถูกขัดจังหวะ"), ABSTAINED: l("Outside scope", "อยู่นอกขอบเขต") };
  states.AWAITING_REVIEW = l("Review the proposed limits", "ตรวจทานเงื่อนไขก่อนคำนวณ"); states.NEEDS_CLARIFICATION = l("Please clarify your request", "โปรดระบุคำขอให้ชัดเจน"); states.APPROVED = l("Plan approved", "ยืนยันเงื่อนไขแล้ว");
  return <div className="local-workflow">
    <header className="workflow-heading"><div><span className="eyebrow">{l("COMPOUND LIBRARY QC & TRIAGE", "ตรวจคุณภาพและคัดกรองชุดสาร")}</span><h1>{l("From compounds to a traceable report.", "จากสารเคมี สู่รายงานที่ตรวจสอบได้")}</h1><p>{l("Choose a real compound library, review the filters, and download your report.", "เลือกชุดสารจริง ตรวจเงื่อนไขคัดกรอง และดาวน์โหลดรายงาน")}</p></div><span className="workflow-scope"><ShieldCheck size={16} />{l("Physicochemical analysis", "วิเคราะห์คุณสมบัติทางเคมี")}</span></header>
    <section className="surface workflow-runtime"><div><span className="eyebrow">{l("OPTIONAL AI ASSISTANT", "ผู้ช่วย AI · เลือกใช้ได้")}</span><h2>{runtime?.model_session_authorized ? l("Ready for a filtering request", "พร้อมรับคำขอคัดกรอง") : l("Start when you need the model", "เริ่มโมเดลเมื่อพร้อมใช้งาน")}</h2><p>{l("Use the assistant to turn an English or Thai request into filters. It stops after 15 minutes or 24 requests. Numerical analysis works without it.", "ผู้ช่วยแปลคำขอภาษาไทยหรืออังกฤษเป็นเงื่อนไขคัดกรอง หยุดเมื่อครบ 15 นาทีหรือ 24 ครั้ง หากไม่ใช้ AI ยังคำนวณด้วยค่าที่กำหนดได้")}</p></div><div className="button-row">{!model?.sessions.some(s => s.state !== "CLOSED") ? <Button variant="outline" disabled={modelBusy || !model} onClick={() => void modelAction("/runtime/start")}>{modelBusy ? l("Starting…", "กำลังเริ่ม…") : l("Start AI assistant", "เริ่มผู้ช่วย AI")}</Button> : model.sessions.filter(s => s.state !== "CLOSED").map(s => <div key={s.session_id}><p>{s.available ? l("Ready", "พร้อม") : l("Preparing or needs review", "กำลังเตรียมหรือต้องตรวจสอบ")} · {s.attempts}/{s.max_calls} · {l("Ends", "สิ้นสุด")} {new Date(s.expires_epoch * 1000).toLocaleTimeString()}</p><Button variant="outline" disabled={modelBusy} onClick={() => void modelAction(`/runtime/${s.session_id}/stop`)}>{l("Stop AI assistant", "หยุดผู้ช่วย AI")}</Button></div>)}</div></section>
    {workspace && <div className="notice-banner" role="status">{l("You are viewing a restored copy. Choose a saved analysis below, or return to your active workspace to create a new analysis.", "คุณกำลังดูสำเนากู้คืน เลือกงานที่บันทึกด้านล่าง หรือกลับพื้นที่งานปัจจุบันเพื่อเริ่มงานใหม่")}<Button variant="outline" size="sm" onClick={() => void chooseWorkspace("")}>{l("Return to active workspace", "กลับพื้นที่งานปัจจุบัน")}</Button></div>}
    <div className="workflow-layout"><section className="surface workflow-compose"><div className="section-heading"><h2>{l("1 · Choose your compounds", "1 · เลือกชุดสาร")}</h2><FileCode2 size={18} /></div><div className="workflow-source"><strong>{l("Real compound structures", "โครงสร้างสารจริง")}</strong><p>{sourceName}</p>{sourceName.startsWith("MoleculeNet") && <p>MoleculeNet HIV · DOI: 10.1039/C7SC02664A</p>}<p>{l("Structures only. No assay labels are used.", "ใช้เฉพาะโครงสร้าง ไม่ใช้ผล assay")}</p><div className="button-row"><Button variant="outline" size="sm" disabled={working || busy || Boolean(workspace)} onClick={() => void loadSample("hiv50")}>50 {l("structures", "โครงสร้าง")}</Button><Button variant="outline" size="sm" disabled={working || busy || Boolean(workspace)} onClick={() => void loadSample("hiv1200")}>1,200</Button></div></div><form onSubmit={e => void start(e)}>
      <details className="workflow-input-preview"><summary>{l("Preview or edit CSV · advanced", "ดูหรือแก้ CSV · ขั้นสูง")}</summary>      <label htmlFor="workflow-csv">{l("Compound CSV", "ไฟล์สารเคมี CSV")}</label><p className="field-note">compound_id, smiles · {l("Up to 2,000 rows / 1 MiB", "สูงสุด 2,000 แถว / 1 MiB")}</p><textarea id="workflow-csv" className="workflow-csv" rows={9} value={csv} onChange={e => { editInput(() => setCsv(e.target.value)); setSourceName(l("Edited input · source unverified", "ข้อมูลแก้ไข · ยังไม่ยืนยันที่มา")); }} required disabled={working || Boolean(workspace)} spellCheck={false} />
</details>
      <label className="workflow-upload"><Upload size={14} />{l("Choose a CSV file", "เลือกไฟล์ CSV")}<input aria-label={l("Upload compound CSV", "นำเข้าไฟล์สารเคมี CSV")} type="file" accept=".csv,text/csv" disabled={working || Boolean(workspace)} onChange={e => void upload(e.target.files?.[0])} /></label>
      <label htmlFor="workflow-mode">{l("2 · How would you like to set the filters?", "2 · ต้องการกำหนดเงื่อนไขอย่างไร?")}</label><select id="workflow-mode" value={mode} onChange={e => editInput(() => setMode(e.target.value))} disabled={working || Boolean(workspace)}><option value="deterministic">{l("Set the numbers myself", "กำหนดตัวเลขด้วยตนเอง")}</option><option value="agent" disabled={!runtime?.model_session_authorized}>{l("Describe the filters to the AI assistant", "บอกเงื่อนไขกับผู้ช่วย AI")}</option></select>
      {mode === "agent" && <><label htmlFor="workflow-goal">{l("Filtering request", "คำขอคัดกรอง")}</label><textarea id="workflow-goal" rows={3} maxLength={2000} value={goal} onChange={e => editInput(() => setGoal(e.target.value))} disabled={working || Boolean(workspace)} /><p className="field-note">{l("The model translates numeric criteria; unspecified limits use the defaults below.", "โมเดลแปลคำขอเป็นเงื่อนไขตัวเลข ค่าที่ไม่ระบุจะใช้ค่าเริ่มต้นด้านล่าง")}</p></>}
      <fieldset disabled={working || Boolean(workspace)}><legend>{mode === "agent" ? l("Defaults for unspecified criteria", "ค่าเริ่มต้นของเกณฑ์ที่ไม่ระบุ") : l("Filter limits", "เกณฑ์คัดกรอง")}</legend><div className="workflow-limits">{([{ key: "molecular_weight_max", label: l("Molecular weight ≤ (g/mol)", "น้ำหนักโมเลกุล ≤ (g/mol)"), min: 1, max: 2000 }, { key: "logp_max", label: l("LogP ≤", "LogP ≤"), min: -20, max: 20 }, { key: "tpsa_max", label: l("Polar surface ≤ (Å²)", "พื้นที่ผิวมีขั้ว ≤ (Å²)"), min: 0, max: 1000 }] as const).map(field => <label key={field.key} htmlFor={field.key}>{field.label}<input id={field.key} type="number" step="any" min={field.min} max={field.max} required value={Number.isNaN(limits[field.key]) ? "" : limits[field.key]} onChange={e => editInput(() => setLimits(old => ({ ...old, [field.key]: e.target.value === "" ? NaN : Number(e.target.value) })))} /></label>)}</div><p className="field-note">{l("Molecular weight: molecule size by mass. LogP: preference for oil versus water. TPSA: polar surface area. These filters do not measure biological activity.", "น้ำหนักโมเลกุลบอกมวลของโมเลกุล LogP บอกความชอบไขมันเทียบกับน้ำ TPSA บอกพื้นที่ผิวที่มีขั้ว ตัวกรองนี้ไม่ได้วัดฤทธิ์ทางชีวภาพ")}</p></fieldset>
      <Button type="submit" disabled={busy || working || Boolean(workspace) || !csv.trim() || !runtime || (mode === "agent" && !runtime.model_session_authorized)}><Play size={15} />{l("Review my filters", "ตรวจเงื่อนไขก่อนคำนวณ")}</Button><p className="field-note">{runtime?.model_session_authorized ? l("The AI assistant is available. Your compounds stay on this computer; only the filtering request is sent to dr-train.", "พร้อมรับคำขอ AI ข้อมูลสารอยู่บนเครื่องนี้ ส่งเฉพาะคำขอคัดกรองไป dr-train") : l("The assistant is off. You can still set the numbers yourself and calculate.", "ผู้ช่วย AI ปิดอยู่ คุณยังกำหนดตัวเลขและคำนวณได้")}</p>
    </form></section><section className="workflow-results">
      {error && <div role="alert" className="error-banner"><strong>{l("Analysis needs attention", "โปรดตรวจสอบงานวิเคราะห์")}</strong><p>{friendlyError(error)}</p><details><summary>{l("Technical details", "รายละเอียดทางเทคนิค")}</summary><p>{error}</p></details><Button variant="outline" size="sm" onClick={() => { setError(""); setRefreshGeneration(g => g + 1); void refreshRuntime().catch(e => setError(String(e.message))); if (job) void open(job.job_id); }}>{l("Refresh saved state", "อ่านสถานะที่บันทึกใหม่")}</Button></div>}
      <div className="workflow-stats">{[["input_rows", l("Input rows", "แถวข้อมูล")], ["valid", l("Valid structures", "โครงสร้างถูกต้อง")], ["selected", l("Within limits", "ผ่านเกณฑ์")], ["rejected", l("Rejected rows", "แถวที่ปฏิเสธ")]].map(([key, label]) => <div className="surface" key={key}><span>{label}</span><strong>{counts?.[key] ?? "—"}</strong></div>)}</div>
      {!job ? <div className="surface workflow-empty"><FlaskConical size={38} strokeWidth={1.2} /><span className="eyebrow">CSV <ArrowRight size={12} /> RDKit <ArrowRight size={12} /> {l("REPORT", "รายงาน")}</span><h2>{workspace ? l("Choose a saved analysis below.", "เลือกงานที่บันทึกไว้ด้านล่าง") : l("Your analysis starts here.", "เริ่มงานวิเคราะห์ของคุณที่นี่")}</h2><p>{l("The sample contains real MoleculeNet HIV structures. Review the exact limits, then compute. Counts appear only after actual execution.", "ตัวอย่างเป็นโครงสร้างจริงจาก MoleculeNet HIV ตรวจเงื่อนไขก่อนเริ่มคำนวณ จำนวนและผลลัพธ์จะแสดงหลังประมวลผลจริง")}</p></div> : <>
        <section className="surface workflow-status" aria-live="polite"><div><span className="eyebrow">{l("SAVED EXECUTION", "สถานะที่บันทึก")}</span><h2>{states[job.state] ?? job.state}</h2><code>{job.job_id.slice(0, 8)} · {l("Attempt", "ครั้งที่")} {job.attempt} · {l("Revision", "รุ่น")} {job.revision}</code></div><div className="button-row">{!workspace && !terminal(job.state) && <Button variant="outline" disabled={busy || job.state === "CANCEL_REQUESTED"} onClick={() => void act("cancel")}>{l("Cancel", "ยกเลิก")}</Button>}{!workspace && ["INTERRUPTED", "CANCELLED"].includes(job.state) && <Button variant="outline" disabled={busy} onClick={() => void act("resume")}>{l("Resume as new attempt", "ทำต่อเป็นครั้งใหม่")}</Button>}{job.state === "COMPLETED" && <a className="workflow-download" href={`${viewBase}/jobs/${job.job_id}/artifacts/bundle.zip`}><ArrowDownToLine size={15} />{l("Download all results", "ดาวน์โหลดผลลัพธ์ทั้งหมด")}</a>}</div></section>
        {!workspace && job.state === "AWAITING_REVIEW" && <section className="surface workflow-review"><h2>{l("3 · Check the filters", "3 · ตรวจเงื่อนไขคัดกรอง")}</h2><p>{l("No descriptor calculation has run yet. Check the exact units and thresholds.", "ยังไม่คำนวณคุณสมบัติโมเลกุล โปรดตรวจหน่วยและเงื่อนไขตัวเลข")}</p>{job.parameters && planSummary(job.parameters)}<Button disabled={busy} onClick={() => void act("approve")}>{l("Approve & compute", "ยืนยันและคำนวณ")}</Button></section>}
        {!workspace && job.state === "NEEDS_CLARIFICATION" && <section className="surface workflow-review"><label htmlFor="workflow-clarification">{l("Provide explicit numeric limits", "ระบุเงื่อนไขตัวเลขให้ชัดเจน")}</label><p>{job.error}</p><textarea id="workflow-clarification" rows={3} value={clarification} maxLength={2000} onChange={e => setClarification(e.target.value)} /><Button disabled={busy || !clarification.trim() || !runtime?.model_session_authorized} onClick={() => void act("clarify")}>{l("Send as a linked new request", "ส่งเป็นคำขอใหม่ที่เชื่อมกับงานเดิม")}</Button></section>}
        {working && <p role="status" className="field-note">{l("Actual work is running. Cancellation may wait for an in-flight model response. Closing this tab does not cancel the job.", "กำลังประมวลผลจริง การยกเลิกอาจต้องรอโมเดลตอบ การปิดหน้านี้จะไม่ยกเลิกงาน")}</p>}
        {job.error && job.state !== "NEEDS_CLARIFICATION" && <div className="error-banner" role="alert"><strong>{l("Retained execution issue", "บันทึกปัญหาการทำงาน")}</strong><p>{friendlyError(job.error)}</p><details><summary>{l("Technical details", "รายละเอียดทางเทคนิค")}</summary><p>{job.error}</p></details><p>{l("No mock result or automatic rerun was used.", "ไม่มีการใช้ผลจำลองหรือรันซ้ำอัตโนมัติ")}</p></div>}
        {job.data && <section className="surface workflow-compounds"><div className="section-heading"><div><h2>{l("Computed compounds", "สารที่คำนวณแล้ว")}</h2><p>RDKit {job.data.rdkit_version} · {l("Current artifact checks passed", "ไฟล์ผลลัพธ์ผ่านการตรวจรุ่นปัจจุบัน")}</p></div><ShieldCheck size={19} /></div><label className="workflow-search" htmlFor="workflow-search">{l("Find a compound", "ค้นหาสาร")}<input id="workflow-search" type="search" placeholder={l("Search by ID or SMILES", "ค้นด้วยรหัสหรือ SMILES")} value={query} onChange={e => setQuery(e.target.value)} /></label><div className="workflow-compound-grid"><div className="table-scroll" tabIndex={0} role="region" aria-label={l("Computed descriptor table", "ตารางคุณสมบัติที่คำนวณ")}><table><thead><tr><th>{l("Compound", "สาร")}</th><th>MW</th><th>LogP</th><th>TPSA</th><th>{l("Filter", "เกณฑ์")}</th></tr></thead><tbody>{compounds.map((c, index) => ({ c, index })).filter(({ c }) => `${c.compound_id} ${c.canonical_smiles}`.toLowerCase().includes(query.toLowerCase())).map(({ c, index }) => <tr key={index} className={index === selected ? "workflow-row-active" : ""}><th scope="row"><button type="button" aria-pressed={index === selected} onClick={() => setSelected(index)}>{c.compound_id}</button></th><td>{c.molecular_weight.toFixed(2)}</td><td>{c.logp.toFixed(2)}</td><td>{c.tpsa.toFixed(2)}</td><td>{c.selected ? l("Within", "ผ่าน") : l("Outside", "ไม่ผ่าน")}</td></tr>)}</tbody></table></div>{compound && <figure className="workflow-molecule"><img src={`${viewBase}/jobs/${job.job_id}/structures/${selected}`} alt={l(`2D structure of ${compound.compound_id}`, `โครงสร้าง 2 มิติของ ${compound.compound_id}`)} /><figcaption><strong>{compound.compound_id}</strong><code>{compound.canonical_smiles}</code></figcaption></figure>}</div><p className="field-note">{l("MW: g/mol · LogP: dimensionless · TPSA: Å². Rejected rows and reasons are in rejected.csv.", "MW: g/mol · LogP: ไม่มีหน่วย · TPSA: Å² แถวที่ไม่รับและเหตุผลอยู่ใน rejected.csv")}</p><div className="workflow-links">{["report.html", "selected.csv", "rejected.csv", "evidence.json", "manifest.json"].map(name => <a key={name} href={`${viewBase}/jobs/${job.job_id}/artifacts/${name}`} target="_blank" rel="noreferrer">{({"report.html": l("Readable report", "รายงานสำหรับอ่าน"), "selected.csv": l("Compounds within limits", "สารที่ผ่านเกณฑ์"), "rejected.csv": l("Rejected rows & reasons", "แถวที่ไม่รับและเหตุผล"), "evidence.json": l("Technical evidence", "หลักฐานทางเทคนิค"), "manifest.json": l("File verification record", "บัญชีตรวจสอบไฟล์") } as Record<string, string>)[name]}<ArrowRight size={12} /></a>)}</div></section>}
        {job.parameters && <details className="surface workflow-detail"><summary>{l("Filters used", "เงื่อนไขตัวเลขที่ใช้จริง")}</summary>{planSummary(job.parameters)}</details>}
        <details className="surface workflow-detail"><summary>{l("Technical details and activity log", "ลำดับการทำงานและหลักฐาน")} · {job.events?.length ?? 0}</summary><ol>{job.events?.map(event => <li key={event.revision}><strong>{states[event.state ?? event.changes?.state ?? ""] ?? event.state ?? event.changes?.state ?? l("Evidence updated", "บันทึกหลักฐาน")}</strong><time>{new Date(event.utc).toLocaleTimeString(locale === "th" ? "th-TH" : "en-GB")}</time><p>{event.detail}</p></li>)}</ol><p>{l("Real provider attempts", "จำนวนการเรียกโมเดลจริง")}: {job.provider_calls.length} · {l("Recorded generated tokens", "โทเคนคำตอบที่บันทึก")}: {job.provider_calls.reduce((sum, c) => sum + (c.tokens ?? 0), 0)}</p><p className="field-note">{l("Technical trace messages retain their original English text.", "ข้อความเทคนิคในบันทึกคงภาษาอังกฤษต้นฉบับ")}</p></details>
      </>}
      <section className="surface workflow-history workflow-backup-panel"><h2>{l("Keep your work safe", "เก็บงานของคุณให้ปลอดภัย")}</h2><p className="field-note">{l("Back up the active workspace, or restore a backup as a separate read-only copy. Original work and AI sessions are not replaced.", "สำรองพื้นที่งานปัจจุบัน หรือเปิดไฟล์สำรองเป็นสำเนาอ่านอย่างเดียว ไม่เขียนทับงานเดิมและไม่เปิด AI เอง")}</p><label className="workflow-upload">{restoreBusy ? l("Checking backup…", "กำลังตรวจไฟล์สำรอง…") : l("Restore a backup · ZIP up to 32 MiB", "กู้คืนไฟล์สำรอง · ZIP ไม่เกิน 32 MiB")}<input type="file" accept=".zip,application/zip" aria-label={l("Restore a backup", "กู้คืนไฟล์สำรอง")} disabled={restoreBusy || working} onChange={e => void restoreFile(e.target.files?.[0])}/></label>{copies.length > 0 && <label className="workflow-workspace-picker">{l("View saved work in", "เลือกพื้นที่งานที่บันทึก")}<select value={workspace} disabled={working || restoreBusy} onChange={e => void chooseWorkspace(e.target.value)}><option value="">{l("Active workspace", "พื้นที่งานปัจจุบัน")}</option>{copies.map((copy, index) => <option key={copy.workspace_id} value={copy.workspace_id}>{l("Restored copy", "สำเนากู้คืน")} {index + 1} · {copy.jobs} {l("analyses", "งาน")}</option>)}</select></label>}{workspace && <p role="status">{l("Viewing a restored copy. Results can be read and downloaded. Switch to Active workspace to create an analysis.", "กำลังดูสำเนากู้คืน เปิดอ่านและดาวน์โหลดผลได้ หากต้องการเริ่มงานใหม่ให้เลือกพื้นที่งานปัจจุบัน")}</p>}</section>
      <section className="surface workflow-history"><div className="section-heading"><h2><History size={16} />{l("Saved analyses", "งานที่บันทึกไว้")}</h2><a href={`${product}/backup`} className="workflow-download" aria-disabled={working || Boolean(workspace)} onClick={e => { if (working || workspace) e.preventDefault(); }}>{l("Back up active workspace", "สำรองพื้นที่งานปัจจุบัน")}</a></div><p className="field-note">{l("Workflow jobs and outputs only. Model sessions are excluded. Up to 32 analyses per workspace. Restoring creates a separate copy.", "สำรองเฉพาะงานและผลลัพธ์ ไม่รวมรอบโมเดล จัดเก็บได้ 32 งานต่อพื้นที่งาน การกู้คืนสร้างสำเนาแยกต่างหาก")}</p>{saved.length ? <div>{saved.map(s => <button type="button" key={s.job_id} disabled={busy || working} onClick={() => void open(s.job_id)}><span>{new Date(s.created_utc).toLocaleString(locale === "th" ? "th-TH" : "en-GB", { dateStyle: "short", timeStyle: "short" })}</span><span>{states[s.state] ?? s.state}</span><ArrowRight size={14} /></button>)}</div> : <p className="field-note">{l("No saved analyses yet.", "ยังไม่มีงานที่บันทึก")}</p>}</section>
    </section></div>
    <aside className="workflow-boundary"><ShieldCheck size={18} /><div><strong>{l("What this result means", "ขอบเขตของผลลัพธ์")}</strong><p>{l("Descriptor filters are not biological activity, safety or clinical efficacy predictions. The model proposes numeric criteria for explicit review. RDKit computes all descriptors; export uses verified local files. External agent comparison was not run because native benchmark admission did not pass; superiority and user benefit are unestablished.", "เกณฑ์คุณสมบัติโมเลกุลไม่ใช่การทำนายฤทธิ์ ความปลอดภัย หรือประสิทธิผลทางคลินิก โมเดลเสนอเงื่อนไขตัวเลขให้ตรวจทาน RDKit คำนวณคุณสมบัติจริง และส่งออกจากไฟล์ที่ตรวจสอบแล้ว ยังไม่ได้รันการเปรียบเทียบ agent ภายนอก เพราะข้อมูลไม่ผ่านด่านความพร้อม จึงยังสรุปความเหนือกว่าหรือประโยชน์ต่อผู้ใช้ไม่ได้")}</p></div></aside>
  </div>;
}
