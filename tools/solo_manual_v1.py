"""English owner guide, with genuine served-app screenshots and PDF checks."""
import json,subprocess,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from tools.solo_control_v1 import ROOT,ACCOUNT,PUBLIC,digest,write_new
from reportlab.platypus import SimpleDocTemplate,Paragraph,Spacer,Image,PageBreak,Table,TableStyle
from reportlab.lib.styles import getSampleStyleSheet,ParagraphStyle
from reportlab.lib import colors
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.enums import TA_LEFT
from pypdf import PdfReader

if __name__=='__main__':
    regular=Path('C:/Windows/Fonts/segoeui.ttf');bold=Path('C:/Windows/Fonts/segoeuib.ttf')
    pdfmetrics.registerFont(TTFont('Owner',str(regular)));pdfmetrics.registerFont(TTFont('OwnerBold',str(bold)))
    pdfmetrics.registerFontFamily('Owner',normal='Owner',bold='OwnerBold',italic='Owner',boldItalic='OwnerBold')
    style=getSampleStyleSheet()
    style.add(ParagraphStyle(name='OwnerBody',fontName='Owner',fontSize=10.4,leading=16,textColor=colors.HexColor('#443c3b'),spaceAfter=10))
    style.add(ParagraphStyle(name='OwnerTitle',fontName='OwnerBold',fontSize=31,leading=38,textColor=colors.HexColor('#78384b'),spaceAfter=20))
    style.add(ParagraphStyle(name='OwnerHead',fontName='OwnerBold',fontSize=20,leading=27,textColor=colors.HexColor('#78384b'),spaceAfter=16))
    style.add(ParagraphStyle(name='OwnerSmall',fontName='Owner',fontSize=8.5,leading=13,textColor=colors.HexColor('#776c65'),spaceAfter=10))
    story=[]
    def para(text,kind='OwnerBody'):story.append(Paragraph(text,style[kind]))
    def step(n,title,body):para(f'<b>{n}. {title}</b><br/>{body}')
    def picture(name,maxw=475,maxh=310):
        image=Image(str(PUBLIC/'screens'/name));image._restrictSize(maxw,maxh);story.append(image);story.append(Spacer(1,9))
    def page(title):story.append(PageBreak());para(title,'OwnerHead')
    para('CuraLoop<br/>Solo Product v1','OwnerTitle')
    para('A practical owner guide','OwnerHead')
    para('<b>Compound Library QC &amp; Physicochemical Triage</b><br/>Choose real compounds. Review the filters. Compute and collect your report.')
    picture('20-final-start-en.png',maxw=440,maxh=355)
    para('Actual localhost application. English and Thai interfaces. Single owner on the existing Windows machine. 15 November 2026.','OwnerSmall')
    para('<b>Scope:</b> real molecular descriptors and filtering. This tool does not predict assay activity, clinical safety or treatment efficacy.')
    page('Your first analysis, without code')
    step(1,'Open the workbench','Double-click <b>Start-Solo-Product.cmd</b>. Your browser opens the molecular workflow at localhost. No AI session starts automatically.')
    step(2,'Choose real structures','Use the named <b>50 structures</b> sample for a quick run, or the retained <b>1,200</b> MoleculeNet HIV subset. Alternatively choose your own CSV. Raw CSV editing is optional and stays under Advanced.')
    step(3,'Set the numbers','Choose <b>Set the numbers myself</b>. Molecular weight is in g/mol; LogP describes lipophilicity; TPSA is polar surface area in square angstroms. Defaults are MW 500, LogP 5 and TPSA 140.')
    step(4,'Review and approve','Click <b>Review my filters</b>. Check the readable limits and units, then <b>Approve &amp; compute</b>. The report appears after an actual RDKit calculation.')
    picture('22-final-compound-search-en.png',maxw=475,maxh=265)
    para('Actual example: the real 50-row sample gave 50 valid structures, 30 within the default limits and zero rejected rows. Search for an ID, then select it to change the 2D drawing.','OwnerSmall')
    page('Ask the AI assistant for filters')
    step(1,'Start explicitly','Click <b>Start AI assistant</b>. It uses the retained Typhoon 12B model on the authorized dr-train machine. Your compounds and descriptor calculations stay on this computer; only the filtering request and default limits go to the model.')
    step(2,'Describe exact criteria','Choose <b>Describe the filters to the AI assistant</b>. For example: MW at most 500 g/mol, LogP at most 5, TPSA at most 140 square angstroms. English and Thai requests are supported.')
    step(3,'Check its proposal','The model proposes numbers. You approve them before RDKit computes anything. If a criterion is vague or its unit is incompatible, provide the missing number/unit as a linked new request. Original responses are preserved.')
    picture('11-no-code-real-plan-en.png',maxw=475,maxh=195)
    para('A genuine model proposal captured during acceptance. The final interface uses this same readable filter review.','OwnerSmall')
    para('<b>Know the limits.</b> The default assistant session ends after 15 minutes or 24 attempts and has a 30 CPU-minute bound. An in-flight response may take time to cancel. There is no paid provider fallback. Numerical mode remains available when the assistant is off.')
    para('When finished, click <b>Stop AI assistant</b>. The app stops its owned session and collects its evidence. Finish or cancel your analysis, then double-click <b>Stop-Solo-Product.cmd</b> to close the server. Closing only the browser tab does not cancel work.')
    page('Reports, saved work and recovery')
    step(1,'Download the result','Use <b>Download all results</b> for the ZIP, or choose <b>Readable report</b>, <b>Compounds within limits</b> and <b>Rejected rows &amp; reasons</b>. Technical evidence is available separately. A file that no longer matches its verification record is refused.')
    step(2,'Reopen an analysis','Saved analyses show their date, time and state. Opening a completed result does not call AI again. Input or filter edits clear the current result selection; start a new analysis to compute changed inputs.')
    step(3,'Back up your active workspace','Finish or cancel active work, then click <b>Back up active workspace</b>. Keep that ZIP in a safe location. It contains your workflow inputs and outputs, not model weights, SSH keys or the complete research repository.')
    step(4,'Restore through the page','Click <b>Restore a backup</b>, choose the saved ZIP up to 32 MiB, and open an analysis from the restored copy. Restoration verifies files and creates a <b>separate read-only workspace</b>. It does not replace original work or start AI.')
    step(5,'Return to active work','Use <b>Return to active workspace</b> or the workspace selector to create an analysis. Full restoration into a new active data folder is an advanced operator option described in the bilingual quickstart.')
    para('<b>If a run was interrupted:</b> startup marks it for review. It does not replay the old request. Stop/review the old AI session, start a new bounded session if needed, and explicitly resume as a new attempt. The original attempt and any unknown cost remain recorded.')
    para('<b>If the app stops responding:</b> restart it, then choose Refresh saved state. Completed work stays saved. Technical details are expandable; they are not required for the normal workflow.')
    para('Backups of private compound libraries also contain those private inputs and requests. Keep them in private storage.','OwnerSmall')
    page('Data, limits and what was tested')
    para('<b>Primary sample:</b> MoleculeNet HIV / NCI DTP AIDS Antiviral Screen. The product supplies only identifiers and molecular structures from an existing exposed historical subset, with exact file hashes and source attribution. It does not use activity labels.')
    para('MoleculeNet paper: <link href="https://doi.org/10.1039/C7SC02664A" color="#78384b">10.1039/C7SC02664A</link>.<br/>Dataset and CC BY 4.0 statement: <link href="https://tdcommons.ai/single_pred_tasks/hts/#hiv" color="#78384b">TDC HIV dataset page</link>.','OwnerSmall')
    para('An existing NCATS Tox21 Challenge 2014 AhR / PubChem AID 743122 structure projection was used for local acceptance only. It is not distributed as a public sample; commercial/raw-data clearance is not established. No activity labels were used.')
    rows=[['Boundary','Current limit'],['Compound CSV','2,000 rows; 1 MiB; compound_id and smiles only'],['Active work','One analysis and one model request at a time'],['Saved analyses','32 per active workspace'],['Web restore','32 MiB ZIP; separate read-only copy'],['Model runtime','Existing authorized SSH, image/model cache and free GPU'],['Deployment','Localhost, single user; no public hosting or team connector']]
    table=Table([[Paragraph(x,style['OwnerSmall']) for x in row] for row in rows],colWidths=[115,360]);table.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),colors.HexColor('#f2e5df')),('VALIGN',(0,0),(-1,-1),'TOP'),('LINEBELOW',(0,0),(-1,-1),.3,colors.HexColor('#ded3c9')),('LEFTPADDING',(0,0),(-1,-1),9),('RIGHTPADDING',(0,0),(-1,-1),9),('TOPPADDING',(0,0),(-1,-1),7),('BOTTOMPADDING',(0,0),(-1,-1),4)]));story.append(table);story.append(Spacer(1,15))
    para('<b>Observed checks:</b> 24/24 fixed paired EN/TH software cases, including real model calls and actual RDKit results; 58 product/archive checks; 32 frontend checks; live interruption and explicit resume; app restart, backup/restore and same-host fresh-folder/new-venv rehearsal.')
    para('These are developer-run software checks, not independent expert or external-user validation, a winning agent benchmark, a clinical result or journal readiness. The research archive and C Workspace retain their original limitations. Protected final16, private CF1 rows and hidden outcomes remain closed.')
    para('Supported operation is on the existing Windows host. A fresh OS, cross-platform operation and fresh online dependency resolution were not tested. See the bilingual owner quickstart and the final evidence report in docs/08_agent_rd.','OwnerSmall')
    output=ROOT/'docs/manual/CuraLoop-Solo-Product-v1-Guide-EN.pdf';assert not output.exists()
    def footer(canvas,doc):
        canvas.setStrokeColor(colors.HexColor('#ded3c9'));canvas.line(46,40,549,40);canvas.setFont('Owner',8);canvas.setFillColor(colors.HexColor('#776c65'));canvas.drawString(46,26,'CuraLoop Solo Product v1 | Owner guide | Developer-tested software');canvas.drawRightString(549,26,str(doc.page))
    doc=SimpleDocTemplate(str(output),pagesize=(595,842),rightMargin=48,leftMargin=48,topMargin=43,bottomMargin=56,title='CuraLoop Solo Product v1 - Owner Guide',author='CuraLoop-RL')
    doc.build(story,onFirstPage=footer,onLaterPages=footer)
    reader=PdfReader(output);text='\n'.join(p.extract_text() or '' for p in reader.pages)
    assert len(reader.pages)==5 and 'No activity labels were used' in text and '24/24' in text
    render=ACCOUNT/'manual-render-v1';render.mkdir(exist_ok=False)
    p=subprocess.run(['pdftoppm','-scale-to','1100','-png',str(output),str(render/'page')],capture_output=True,text=True,timeout=120);assert p.returncode==0,p.stderr
    write_new(PUBLIC/'manual-build-v1.json',dict(status='PASS_BUILD_TEXT_AND_RENDER',pdf=output.relative_to(ROOT).as_posix(),sha256=digest(output),pages=len(reader.pages),rendered_pages=len(list(render.glob('page-*.png'))),visual_review='PENDING_PARENT_IMAGE_INSPECTION'))
    print('PDF built and rendered: five pages')
