# CuraLoop Solo Product v1: owner quickstart / คู่มือเริ่มต้น

Workflow: **Compound Library QC & Physicochemical Triage**.

This release is for one owner on the existing Windows machine. Start the
localhost app, explicitly start a model session only when needed, review its
proposed numeric limits, and run real RDKit calculations. Explicit-limit mode
works without SSH, a GPU or an LLM.

เวิร์กโฟลว์นี้ตรวจคุณภาพไฟล์สารและคัดกรองคุณสมบัติโมเลกุลบนเครื่อง
ใช้ได้คนเดียว เริ่มโมเดลเมื่อพร้อม ตรวจเงื่อนไขก่อนคำนวณ และเก็บผลพร้อมหลักฐาน
โหมดกำหนดค่าตัวเลขใช้ได้โดยไม่เชื่อม dr-train

## Start and stop / เปิดและปิด

From the repository folder, double-click **Start-Solo-Product.cmd**, or use:

```powershell
.venv\Scripts\python.exe scripts\solo_product.py start --open
.venv\Scripts\python.exe scripts\solo_product.py status
```

Open `http://127.0.0.1:8765/workflow`. A second process is refused when the
recorded server is still answering. Startup never starts a model or replays work.

เปิดหน้าที่อยู่ด้านบน การเปิดโปรแกรมไม่เรียกโมเดลและไม่ทำงานเก่าซ้ำ
หากพบโปรแกรมเปิดอยู่แล้ว ให้ใช้ status หรือตรวจหน้าที่เปิดไว้ก่อน

When finished, cancel or finish the current job, click **Stop AI assistant**
if it is running, then double-click **Stop-Solo-Product.cmd**. The command
alternative is:

```powershell
.venv\Scripts\python.exe scripts\solo_product.py stop
```

ก่อนปิด ให้จบหรือยกเลิกงาน แล้วกดหยุดและเก็บหลักฐานของรอบโมเดล
คำสั่งปิดจะปฏิเสธเมื่อยังมีงานหรือรอบโมเดลค้างอยู่

## Real inputs / ข้อมูลจริง

The public examples are **MoleculeNet HIV / NCI DTP AIDS Antiviral Screen**
structure projections: 50 rows for a quick check, or the retained 1,200-row
historical subset. Select either sample in the form. Only `compound_id` and
`smiles` are supplied. Paper: <https://doi.org/10.1039/C7SC02664A>.
TDC states CC BY 4.0 for this HIV dataset:
<https://tdcommons.ai/single_pred_tasks/hts/#hiv>.
See [the exact input provenance](../../examples/solo-product-real/provenance.json).

ตัวอย่างหลักเป็นโครงสร้างจริงจาก MoleculeNet HIV มี 50 หรือ 1,200 แถว
ใช้เฉพาะรหัสสารและ SMILES ไม่มีผล assay ในไฟล์ตัวอย่าง การแก้ไฟล์จะทำให้สถานะ
ที่มาเปลี่ยนเป็นยังไม่ยืนยัน แทนการอ้างว่าเป็นไฟล์ต้นฉบับ

An additional existing **NCATS Tox21 Challenge 2014 AhR, PubChem AID 743122**
600-row development projection was used for local developer acceptance only.
Paper: <https://doi.org/10.3389/fenvs.2015.00085>. Its local-use rights review
does not establish redistribution or commercial clearance, so it is not a
public product sample. No activity labels were used in this workflow.

Tox21 AhR ใช้ตรวจรับภายในเครื่องเท่านั้น ไม่รวมเป็นตัวอย่างแจกจ่าย
และยังไม่รับรองสิทธิ์ใช้ข้อมูลชุดนั้นเชิงพาณิชย์

## Run a workflow / เริ่มงาน

1. Select a real sample or upload a CSV with exactly `compound_id,smiles`.
   Maximum 1 MiB and 2,000 data rows. Missing/duplicate IDs and invalid
   structures receive explicit rejection reasons; no replacement molecules
   are invented.
2. Choose **Set the numbers myself** for a numerical run. For an agent run, click
   **Start AI assistant**, then choose **Describe the filters to the AI assistant**.
   The retained Typhoon 2.1 Gemma3 12B Q4_K_M runs in its own bounded container;
   the existing SSH profile must already work. No key or host configuration is
   created by this release. No paid fallback exists.
3. Enter exact limits in English or Thai, for example:
   `MW <= 500 g/mol, LogP <= 5, TPSA <= 140 square angstrom`.
   Thai: `MW ไม่เกิน 500 g/mol, LogP ไม่เกิน 5 และ TPSA ไม่เกิน 140 ตารางอังสตรอม`.
4. Click **Review my filters**, inspect the exact proposed plan and units, then
   click **Approve & compute**. Before approval, no descriptor computation runs.
   Vague limits or incompatible units request clarification; send a corrected
   request as a linked new job. Original responses remain saved.
5. Inspect valid/rejected/selected row counts, searchable structures, RDKit
   2D drawings, numeric limits and the evidence trail. Download the verified
   ZIP or individual HTML/CSV/JSON files.

เลือกข้อมูล กำหนดเงื่อนไข ตรวจทาน แล้วจึงยืนยันคำนวณ คำว่า “ผ่านเกณฑ์”
หมายถึงผ่านตัวกรอง MW/LogP/TPSA เท่านั้น ไม่ใช่สารออกฤทธิ์หรือปลอดภัย
หากแก้ข้อมูลหรือเงื่อนไข หน้าจอจะล้างการเลือกผลเก่าเพื่อเริ่มงานใหม่

The default UI model lease allows **15 minutes, 30 CPU-minutes and 24 attempts**.
One model request and one molecular job run at a time. A request already in
flight may take time to cancel. Closing a browser tab does not cancel a job.
Expiry, failed calls and recovery do not authorize automatic replay.

## Saved work, recovery and backup / งานที่บันทึกและสำรอง

Saved jobs persist in a dedicated SQLite store, with a **32-job limit per
store**. Use a new `--data` folder for another bounded workspace; do not delete
saved jobs simply to conceal failed attempts. Startup marks interrupted work
for review; reviewed plans and clarification requests remain paused. An old
model session requires explicit stop/review before starting a fresh one.

ผลที่บันทึกเปิดดูใหม่ได้โดยไม่เรียกโมเดล งานที่ถูกขัดจังหวะต้องตรวจและสั่งทำต่อ
อย่างชัดเจน เมื่อครบ 32 งานให้ใช้โฟลเดอร์ข้อมูลใหม่ เก็บสำเนางานเดิมไว้

The **Back up active workspace** button produces a checksummed workflow ZIP.
Finish or cancel active work first. To restore without commands, choose
**Restore a backup**, select that ZIP (up to 32 MiB), then open a saved analysis
in the separate read-only copy. This restores reports without replacing active
work or starting the AI. Use the workspace selector to return to active work.
The advanced command alternative below restores into a new active data folder.

```powershell
.venv\Scripts\python.exe scripts\solo_product.py backup --archive C:\CuraLoopBackups\workflows.zip
.venv\Scripts\python.exe scripts\solo_product.py restore --archive C:\CuraLoopBackups\workflows.zip --destination C:\CuraLoopRestored\app-local-workflow
.venv\Scripts\python.exe scripts\solo_product.py start --data C:\CuraLoopRestored --port 8766 --open
```

The restore destination must **not exist**. The parent data directory may
exist. Restore verifies file identities, the database and completed bundles.
It refuses overwrite and altered files. Runtime sessions, model weights,
SSH credentials and the whole research repository are **not** included, and
restore makes no model calls. Backups contain the input compound structures
and requests supplied by the owner; keep private inputs in private storage.

กู้คืนได้เฉพาะโฟลเดอร์ปลายทางใหม่ ไม่เขียนทับต้นฉบับ สำรองนี้รวมงานและผลลัพธ์
แต่ไม่รวมโมเดล กุญแจ SSH หรือข้อมูลวิจัยทั้งหมด การกู้คืนไม่เรียกโมเดล
หากนำเข้าข้อมูลส่วนตัว ไฟล์สำรองก็มีข้อมูลนั้นด้วย จึงต้องเก็บไว้ในพื้นที่ส่วนตัว

## Research archive / คลังงานเดิม

Expand **Research archive** for Discovery, Retrospective Simulator, Benchmark
Arena, Compound Explorer and historical evidence. **C Workspace** opens the
retained read-only metadata workspace. These pages preserve their original
study/data/rights limitations. They do not run new scientific evaluations.

คลังงานเดิมแยกจากเวิร์กโฟลว์ใหม่ ผลย้อนหลังและค่าจำลองไม่ใช่ผลทดลองใหม่
final16, private CF1 rows และ hidden outcomes ยังคงปิด

## Installation boundary

The existing repository `.venv` and committed frontend build are the supported
entry point. `requirements-solo-product-lock.txt` records observed working
dependency versions. A new folder and a new venv were rehearsed on the same
Windows host by copying retained installed artifacts and verifying them; this
is not a fresh online dependency resolution, fresh OS installation or portable
cross-platform distribution. Building the UI requires the existing Node/npm
environment and `npm run build` in `frontend`. Model use additionally requires
the existing authorized dr-train image, model cache, SSH profile and free GPU.

## Interpretation

Developer-run checks establish bounded software behavior. They are not
independent expert validation, a comparison against other agents, wet-lab
validation, clinical safety, customer value or publication readiness. No new
manuscript or research result is authorized by this product release.
