# Content for the Use cases pages. Keep claims to what Wand actually does.
F = '<span class="plan">Full plan</span>'

def say(t): return f'<div class="say">{t}</div>'

CASES = [
dict(
 slug="sales", domain="Sales", icon="📈",
 title="An AI assistant that does the sales admin, so you can sell",
 desc="How salespeople use Wand to research prospects, write follow-ups, build quotes, keep the pipeline sheet current and get a morning list of deals to chase.",
 lead="Research, follow-ups, quotes and pipeline updates eat the hours you'd rather spend talking to customers. Here's what to hand to Wand, and exactly what to say.",
 card="Prospect research, follow-up emails, quotes and a daily list of deals going quiet.",
 demo=dict(ask="Research Harbor Tile Co. before my 2pm call and draft a one-page brief.",
  steps=["Read their website, news and job posts","Checked our sheet for past orders from them","Wrote a one-page brief in Google Docs"],
  answer="Brief is ready: 3 locations, opening a 4th in March, last ordered oak flooring in June. Three questions to ask are at the bottom."),
 body=f"""
<p>Ask most salespeople where their week goes and the honest answer is not "selling". It's looking people up, writing the same follow-up for the tenth time, rebuilding a quote, and updating a spreadsheet or CRM so the manager can see it. None of that is hard. It's just slow, and it's exactly the kind of work an assistant on your computer can do while you're on the phone.</p>
<p>Wand runs on your Windows PC. It can read websites, work in your spreadsheets and documents, use your calendar, and, with your permission, click through apps the way you would. Below are five jobs worth handing over first.</p>

<h2>1. Walk into every call prepared</h2>
<p>Before a first call you want the basics: what the company does, how big it is, what's changed recently, and whether they've bought from you before. Wand reads their website and recent news, checks your own order sheet, and writes it up on one page.</p>
{say("Research Harbor Tile Co. before my 2pm call. Check their website and recent news, look them up in my Sales sheet, and write a one-page brief with three questions I should ask.")}
<p>The brief is saved in Wand's <strong>Space</strong>, so you can open it again from the app, or put it in a Google Doc if you've connected Google {F}.</p>

<h2>2. Turn rough call notes into a follow-up</h2>
<p>Type or paste your notes the way you wrote them, typos and all. Wand turns them into a clear follow-up email with the next steps you agreed, and a short summary for your CRM.</p>
{say("Here are my notes from the call with Dana at Harbor Tile: … Write a friendly follow-up email confirming the sample delivery on Friday, and a 3-line summary I can paste into the CRM.")}
<p>Wand shows you the draft first. If you want it sent or the CRM updated, it can do that in your browser with screen control, and it asks before it presses send.</p>

<h2>3. Build a quote from your price list</h2>
<p>If your prices live in an Excel or Google Sheets file, Wand can look up the items, do the maths, apply the discount you name, and produce a tidy quote in Word or Google Docs, plus a PDF to attach.</p>
{say("Make a quote for Harbor Tile: 450 sq ft of white oak and 120 sq ft of slate, 8% discount. Use prices from my Price List sheet and my usual quote template. Save it as a PDF too.")}
<div class="callout"><b>Check the numbers.</b> Wand does the arithmetic in the spreadsheet itself rather than in its head, but you're the one sending the quote. Give it a quick read before it goes out.</div>

<h2>4. Keep the pipeline sheet honest</h2>
<p>Pipeline spreadsheets go stale because updating them is nobody's favourite job. Tell Wand what changed in a sentence and let it find the right row.</p>
{say("In my Pipeline sheet: Harbor Tile moved to 'Quote sent', value $6,200, next step 'call Thursday'.")}

<h2>5. Get a morning list of deals going quiet</h2>
<p>This is where <strong>Automations</strong> {F} come in: a request Wand runs on its own on a schedule. Each automation keeps its own log, so you can see what it found every day.</p>
{say("Every weekday at 8am, check my Pipeline sheet for deals with no activity in 7 days and list them with the last note and a suggested next step.")}
<p>Connect <strong>Telegram</strong> {F} and the list arrives on your phone before you get to your desk. You can reply from Telegram too, for example "draft a check-in email for the first three".</p>

<h2>Staying in charge</h2>
<p>You pick how much Wand does on its own. <em>Ask every step</em> shows you each action first. <em>Ask before changes</em> lets it read and research freely but stops before it sends, saves or edits anything. <em>Full auto</em> {F} lets it finish the job without stopping. Most people start in the middle and loosen up once they trust it.</p>
<p>Wand remembers the things you tell it to remember, like your sign-off, your discount rules or which sheet is the real pipeline, so you don't repeat yourself.</p>

<h2>Where to start</h2>
<ol>
<li>Download Wand and follow the setup guide (a few minutes).</li>
<li>Try the call-prep request above on your next meeting.</li>
<li>Once you like the result, turn the morning check into an automation.</li>
</ol>
"""),

dict(
 slug="finance", domain="Finance", icon="💰",
 title="Month-end without the copy-paste: Wand for finance and bookkeeping",
 desc="How finance teams and bookkeepers use Wand to match bank exports to the ledger, sort expenses, chase unpaid invoices and build the monthly report in Excel or Google Sheets.",
 lead="Most of month-end is matching, sorting and formatting numbers that already exist. Wand works directly in your spreadsheets to do that part, and leaves the judgement calls to you.",
 card="Bank-to-ledger matching, expense sorting, overdue invoice lists and the monthly report.",
 demo=dict(ask="Match November's bank export against the ledger and show me what doesn't line up.", model="GPT",
  steps=["Opened bank-nov.csv and Ledger.xlsx","Matched 212 of 219 transactions by date and amount","Listed 7 unmatched items in a new tab"],
  answer="7 items need a look: 4 card fees missing from the ledger, 2 deposits a day off, and 1 duplicate entry on Nov 14. Details are in the 'Unmatched' tab."),
 body=f"""
<p>Finance work is full of jobs where the thinking takes five minutes and the copying takes two hours. Matching a bank export to the books. Putting 300 card transactions into categories. Working out who owes you money and for how long. Turning a trial balance into something the owner will actually read.</p>
<p>Wand works <strong>inside</strong> your spreadsheets. It opens Excel workbooks on your PC, or Google Sheets {F}, writes real formulas, adds tabs, and saves. You see every change, and you decide what's final.</p>

<h2>1. Reconcile the bank export</h2>
<p>Download the month's transactions from your bank as CSV, drop the file into Wand, and point it at your ledger.</p>
{say("Match bank-nov.csv against the November tab in Ledger.xlsx by date and amount, allowing a 2-day difference. Put anything unmatched in a new tab called Unmatched, with a note on what's likely going on.")}
<p>Wand does the matching with the spreadsheet itself, so the results are formulas and rows you can check, not numbers it made up. Anything it can't match is set aside for you to look at.</p>

<h2>2. Sort expenses into categories</h2>
<p>Give Wand your list of categories, or a few past months that are already sorted, and it fills in the rest, flagging anything it isn't sure about instead of guessing.</p>
{say("Put a category on every row in the Card Expenses sheet, using the same categories as last month. Highlight any you're unsure about in yellow.")}

<h2>3. Chase unpaid invoices</h2>
<p>Wand can read your invoice list or aging report, find what's overdue, and draft polite reminders, firmer for 60 days than for 15.</p>
{say("From the Invoices sheet, list every unpaid invoice more than 30 days old, sorted by amount. Draft a short reminder email for each customer, firmer for anything over 60 days.")}
<p>The emails come to you as drafts. If you want, Wand can send them from your webmail with screen control, after you approve each one.</p>

<h2>4. Build the monthly report</h2>
<p>Turn the numbers into a short report: revenue and costs against budget, the three biggest changes, and a sentence or two on why. Wand can build it as a Word document, a PowerPoint deck, or Google Docs and Slides {F}.</p>
{say("Make a 5-slide monthly report from the Summary tab in Budget.xlsx: revenue vs budget, top 3 cost variances with a one-line explanation each, cash position, and next month's watch list.")}

<h2>5. Put the routine checks on a schedule</h2>
<p>With <strong>Automations</strong> {F}, recurring checks run without you asking:</p>
{say("Every Monday at 9am, check the Invoices sheet for anything that became overdue last week and send me the list.")}
<p>With Telegram connected {F}, the list goes straight to your phone.</p>

<h2>What Wand should and shouldn't do</h2>
<div class="callout"><b>You stay the accountant.</b> Wand prepares, matches and drafts. It doesn't make accounting decisions, and it's not tax or financial advice. Review its work before anything is filed, paid or sent.</div>
<ul>
<li><strong>Logins stay with you.</strong> Wand doesn't need your bank password. Download the export yourself and give Wand the file.</li>
<li><strong>Know where data goes.</strong> To do the work, the content Wand reads is sent to the AI company you picked (Anthropic, OpenAI or Google) under their terms. Your files otherwise stay on your PC. Our <a href="/privacy.html">Privacy Policy</a> has the details.</li>
<li><strong>Use "Ask before changes"</strong> for anything that edits the books, so every change waits for your OK.</li>
</ul>

<h2>Where to start</h2>
<p>Pick last month, which you've already closed, and ask Wand to reconcile it. Since you know the right answer, it's the fastest way to see how far you can trust it.</p>
"""),

dict(
 slug="operations", domain="Operations", icon="⚙️",
 title="Wand for operations: stock checks, supplier prices and daily reports",
 desc="How operations managers use Wand to watch stock levels, compare supplier prices, file paperwork, write procedures and get a daily report without building it by hand.",
 lead="Operations is a hundred small checks a day. Wand can run the repetitive ones, pull the answers together, and tell you only what needs a decision.",
 card="Reorder alerts, supplier price checks, file tidying, SOPs and a daily status report.",
 demo=dict(ask="Check the Inventory sheet and tell me what needs reordering this week.",
  steps=["Read stock levels and reorder points","Worked out weeks of cover from the last 8 weeks of sales","Drafted purchase orders for 5 items"],
  wait="Waiting for you to approve the POs",
  answer="5 items are below their reorder point. Oak 7\" is the urgent one, with about 6 days of stock left. Draft POs are ready to review."),
 body=f"""
<p>Operations work rarely needs genius. It needs someone to look at the stock sheet every morning, check three supplier websites for prices, rename forty scanned delivery notes, and write the same status update for the team. Wand is that someone, running on your PC.</p>

<h2>1. Know what to reorder before you run out</h2>
<p>If stock lives in a spreadsheet, Wand can compare it with your reorder points and recent sales, then draft the purchase orders.</p>
{say("Check the Inventory sheet. For every item below its reorder point, work out weeks of cover from the last 8 weeks of sales, and draft a PO in my PO template for anything under 2 weeks.")}
<p>Make it an <strong>Automation</strong> {F} that runs every morning, and turn on Telegram {F} to get the result on your phone. You only hear about the items that matter.</p>

<h2>2. Compare supplier prices</h2>
<p>Wand can visit supplier websites, look up the items you buy, and put the prices side by side.</p>
{say("Check today's price for 12mm birch ply, 4x8, at these three suppliers' websites and add them to the Supplier Prices sheet with today's date.")}
<div class="callout"><b>Some sites need you.</b> If a site needs a login or blocks automated visits, Wand will tell you rather than work around it. For portals you log into, Wand can use screen control in your browser while you're signed in, with your approval.</div>

<h2>3. Tidy up the paperwork</h2>
<p>Scanned delivery notes, invoices named "scan0043.pdf", folders nobody can find anything in. Wand can sort and rename files on your PC according to rules you give it.</p>
{say("In Downloads\\Delivery notes, rename each PDF to supplier-date-PO number from what's written on it, and move them into a folder per month.")}
<p>Wand lists the changes before it makes them. Everything it creates or edits also shows up in <strong>Space</strong>, so you can find it later.</p>

<h2>4. Write procedures people will actually follow</h2>
<p>Talk Wand through how a job is done, in your own words, and it writes a clear step-by-step SOP in Word or Google Docs {F}.</p>
{say("Turn these notes into a one-page SOP for receiving a delivery, with a checklist at the end: …")}

<h2>5. One daily report from five places</h2>
<p>Opening the stock sheet, the orders sheet, the calendar and two emails to write a three-line update is a waste of a good morning.</p>
{say("Every weekday at 7:30am, summarise yesterday's orders, anything out of stock, and today's deliveries from my calendar into a short report.")}

<h2>Teach it once with Skills</h2>
<p>When a job has a fixed way of being done, like your PO format or the way you name files, save it as a <strong>Skill</strong>. Wand follows the same recipe every time, and anyone using Wand on that PC gets the same result.</p>

<h2>Where to start</h2>
<p>Start with the reorder check. It's read-only until you approve the POs, so there's nothing to break, and you'll see within a week whether it catches what you would have caught.</p>
"""),

dict(
 slug="marketing", domain="Marketing", icon="📣",
 title="Wand for marketing: competitor watch, content and campaign reports",
 desc="How marketers use Wand to keep an eye on competitors, plan and draft content, turn one piece into many, and build campaign reports from platform exports.",
 lead="Small marketing teams have more channels than hours. Wand handles the research, first drafts and reporting so you can spend your time on the ideas.",
 card="Competitor checks, content calendars, first drafts, repurposing and campaign reports.",
 demo=dict(ask="Check our three competitors' websites for new offers this week and summarise what changed.", model="Gemini",
  steps=["Visited 3 competitor sites and their blogs","Compared with last week's notes","Added the changes to the Competitor Watch sheet"],
  answer="Two changes: Coastline Floors launched a 15% spring promo, and Urban Plank added free in-home measuring. No change from the third."),
 body=f"""
<p>Marketing in a small business is usually one person doing the job of four: researcher, writer, designer and analyst. Wand can't replace your taste, but it can take the legwork out of most of the week.</p>

<h2>1. Keep an eye on competitors</h2>
<p>Wand visits the websites you name, reads what's there, and compares it with what it found last time.</p>
{say("Every Monday, check the websites of Coastline Floors, Urban Plank and Oakline for new offers, prices or products, and add what changed to my Competitor Watch sheet.")}
<p>As an <strong>Automation</strong> {F}, it runs every week and keeps a running log, so you notice trends, not just this week's sale.</p>

<h2>2. Plan the content calendar</h2>
{say("Make a content calendar for March in a new Google Sheet: 3 posts a week across Instagram and Facebook, around our spring sale, with a topic, a hook and a call to action for each.")}
<p>Google Sheets needs the Google connection {F}. Excel works the same way on your PC.</p>

<h2>3. First drafts in your voice</h2>
<p>Give Wand a few things you've written before and ask it to remember your style. Its <strong>memory</strong> keeps notes like "short sentences, no exclamation marks, always mention free measuring" so you don't repeat them.</p>
{say("Draft this month's newsletter: the spring sale, a tip on choosing flooring for kitchens, and a customer project photo I'll add later. Keep it under 300 words.")}

<h2>4. Turn one piece into many</h2>
<p>A blog post can become a newsletter section, five social posts and a short slide deck for the sales team.</p>
{say("Turn the blog post in kitchen-flooring.docx into 5 Instagram captions, a 3-paragraph newsletter section, and a 6-slide PowerPoint for the showroom team.")}

<h2>5. Campaign reports without the spreadsheet wrestling</h2>
<p>Export the results from your ad or email platform as CSV and drop the files into Wand.</p>
{say("Using these three CSV exports, make a one-page report for February: spend, clicks, leads and cost per lead by channel, with a chart and three takeaways.")}
<div class="callout"><b>Your numbers, your call.</b> Wand calculates in the spreadsheet so you can check it, and it tells you when the data doesn't support a conclusion. The decisions about budget stay with you.</div>

<h2>Publishing</h2>
<p>Wand can post for you using screen control in your browser, but by default it shows you everything first. Leave it on <em>Ask before changes</em> for anything public-facing. A second look is cheap; a typo in an ad isn't.</p>

<h2>Where to start</h2>
<p>Set up the weekly competitor check. It takes one message, runs on its own, and by the end of the month you'll have a record you never had time to keep.</p>
"""),

dict(
 slug="hr", domain="HR & recruiting", icon="🧑‍💼",
 title="Wand for HR and recruiting: scheduling, onboarding and paperwork",
 desc="How HR teams and hiring managers use Wand to organise applications, schedule interviews, build onboarding plans and keep policies and trackers up to date, while people make the decisions.",
 lead="HR runs on documents, calendars and checklists. Wand takes on the organising, so you have more time for the people part.",
 card="Application summaries, interview scheduling, onboarding plans, policies and trackers.",
 demo=dict(ask="Set up interviews with the 4 shortlisted candidates next week, avoiding my busy times.",
  steps=["Checked your calendar for next week","Found 6 open 45-minute slots","Drafted invites for each candidate"],
  wait="Waiting for you to approve the invites",
  answer="4 interviews are planned for Tue–Thu. Each invite has the video link and the job description. Shall I add them to your calendar and send them?"),
 body=f"""
<p>Hiring and looking after a team involve a surprising amount of admin: reading applications, juggling calendars, writing offer letters, keeping onboarding checklists and leave trackers current. Wand does that groundwork on your PC, in the documents and calendars you already use.</p>

<h2>A ground rule first</h2>
<div class="callout"><b>People make people decisions.</b> Use Wand to organise and summarise, not to decide who gets hired, promoted or let go. Ask it to compare candidates against the job's written requirements, and always read the applications yourself. Employment laws about using AI in hiring differ by country and state, so check what applies to you.</div>

<h2>1. Organise applications</h2>
<p>Drop a folder of CVs into Wand and ask for a structured summary against the requirements in the job ad: experience, certifications, availability. It shouldn't rank people by gut feel.</p>
{say("For each CV in this folder, fill a row in a new sheet: name, years in flooring installation, licences held, earliest start date, and which of the 5 must-haves in job-ad.docx they clearly meet. Don't score or rank them.")}

<h2>2. Schedule interviews</h2>
<p>With Google Calendar connected {F}, Wand finds open time and drafts the invites. It asks before anything goes on your calendar or out to a candidate.</p>
{say("Find 45-minute slots for 4 interviews next Tue to Thu, avoiding my meetings, and draft invites with the video link.")}

<h2>3. Onboarding plans and letters</h2>
{say("Write a first-week onboarding plan for a new showroom assistant starting March 3, plus a welcome email. Use our Employee Handbook.docx for policies.")}
<p>For documents you produce often, like offer letters, save your template and instructions as a <strong>Skill</strong> so every letter comes out the same way.</p>

<h2>4. Keep policies and trackers current</h2>
<p>Leave balances, training due dates and certification expiries usually live in a spreadsheet that's never quite up to date.</p>
{say("Every Monday, check the Training sheet and list anyone whose forklift certification expires in the next 60 days.")}
<p>That's an <strong>Automation</strong> {F}. Results can go to your phone through Telegram {F}.</p>

<h2>Privacy</h2>
<p>Employee and candidate information is personal data. Wand keeps your files on your PC. The text it reads to do a task is sent to the AI company you chose (Anthropic, OpenAI or Google) under their terms. Only give Wand what the task needs, and follow your own data rules. Our <a href="/privacy.html">Privacy Policy</a> explains what Wand does with data.</p>

<h2>Where to start</h2>
<p>Try the interview scheduling request. It saves the most back-and-forth, and nothing is sent until you approve it.</p>
"""),

dict(
 slug="customer-support", domain="Customer support", icon="💬",
 title="Wand for customer support: faster replies, better FAQs, clear reports",
 desc="How support teams use Wand to draft replies from their own help docs, keep FAQs current, look up orders, and turn ticket exports into a weekly report of what customers are asking.",
 lead="Most support questions have been answered before. Wand finds the answer in your own documents and drafts the reply, and you send it.",
 card="Replies drafted from your docs, order lookups, FAQ updates and weekly ticket reports.",
 demo=dict(ask="Draft a reply to this customer asking whether vinyl plank works in a bathroom.",
  steps=["Searched your Product Guide and FAQ","Found the moisture rating and install notes","Drafted a reply in your usual tone"],
  answer="Draft ready. It confirms the waterproof rating, recommends sealing the edges, and links the install guide. Want me to make it shorter?"),
 body=f"""
<p>Good support is fast, accurate and kind. The accurate part is usually where time goes: finding the right page in the product guide, checking the order, and making sure the answer matches what you told the last customer.</p>

<h2>1. Drafts based on your own docs</h2>
<p>Keep your product guides, FAQs and policies in a folder, or in Google Docs {F}, and tell Wand to answer from those, not from general knowledge.</p>
{say("Using only our Product Guide and Returns Policy, draft a reply to this customer: … If the documents don't answer it, say so instead of guessing.")}
<p>Ask Wand to <strong>remember</strong> your tone ("warm, short, sign off as the Harbor team") and it will use it every time.</p>

<h2>2. Look up orders</h2>
<p>If orders are in a spreadsheet, Wand can find them directly. If they're in a web system, it can use screen control in your browser while you're logged in, with your approval.</p>
{say("Find order 10482 in the Orders sheet and tell me the delivery date and what was in it.")}

<h2>3. Keep the FAQ up to date</h2>
{say("Here are 20 customer emails from this week. Which questions aren't covered in our FAQ? Draft answers for the top 5, based on the Product Guide.")}

<h2>4. A weekly report of what customers are asking</h2>
<p>Export last week's tickets from your help desk as CSV.</p>
{say("From this ticket export, group last week's tickets by topic, count them, compare with the week before, and list the 3 issues that grew the most with an example of each.")}
<p>Run it every Monday as an <strong>Automation</strong> {F}, using the latest export in a folder you choose.</p>

<h2>Keep a human on the send button</h2>
<div class="callout"><b>Review before replying.</b> Wand drafts; you send. For refunds, complaints or anything with legal or safety weight, read the reply carefully, and keep Wand on <em>Ask before changes</em> so nothing goes out on its own.</div>

<h2>Where to start</h2>
<p>Pick the five questions you answer most often and ask Wand to draft answers from your documents. If the drafts are good, you've found your first hour a day.</p>
"""),

dict(
 slug="management", domain="Management", icon="🧭",
 title="A sales manager's week with Wand: briefings, team pipeline and one-on-ones",
 desc="How a sales manager uses Wand to get a morning briefing, review the team pipeline, prepare one-on-ones, turn meeting notes into actions and send the monthly forecast. The same ideas work for any manager.",
 lead="Take a sales manager with six reps. Their days go on collecting numbers, chasing updates and writing reports. Here's how Wand handles the collecting, so the manager can coach and close.",
 card="A sales manager's morning briefing, pipeline review, one-on-one prep and monthly forecast.",
 demo=dict(ask="Give me my morning briefing: team sales yesterday, deals at risk, and today's meetings.",
  steps=["Totalled yesterday's orders by rep from the Sales sheet","Found deals with no activity in 7+ days","Read today's calendar"],
  answer="Team sold $18,240 yesterday (Maya led with $5,100). 4 deals look at risk, 3 of them Jordan's. You have the regional call at 10 and two one-on-ones this afternoon."),
 body=f"""
<p>Picture a sales manager at a flooring distributor with six reps, a team pipeline in Google Sheets, a weekly team meeting, one-on-ones and a monthly forecast for the owner. Selling and coaching are the job. Collecting the numbers for them is the chore, and it's the chore Wand is good at. The same approach works for any manager. Swap "deals" for "projects" or "tickets".</p>

<h2>Monday, 7:30am: the briefing is already there</h2>
<p>Set it up once as an <strong>Automation</strong> {F}:</p>
{say("Every weekday at 7:30am, brief me: yesterday's sales by rep from the Sales sheet, deals with no activity in 7 days, and today's meetings. Keep it under 10 lines.")}
<p>With Telegram connected {F}, it arrives on your phone. Reply "draft a nudge to Jordan about his three stalled deals" and Wand starts on it at your desk.</p>

<h2>Monday, 9am: pipeline review in minutes</h2>
{say("Review the team Pipeline sheet: total by stage and by rep, deals that slipped their close date, and anything over $10k with no next step. Put it in a new tab called Review.")}
<p>Wand writes the totals as formulas in the sheet, so you can click any number and see where it came from.</p>

<h2>Tuesday: prepared for every one-on-one</h2>
{say("Prepare my one-on-one with Maya: her results this month against target, her open deals by stage, what we agreed last time (from my 1:1 Notes doc), and two coaching points.")}

<h2>Wednesday: team meeting to action list</h2>
<p>Paste your rough notes or the meeting transcript.</p>
{say("From these notes, list every action with an owner and due date, add them to the Team Tasks sheet, and draft a short recap for the team.")}

<h2>Friday: nobody's commitments slip</h2>
{say("Every Friday at 3pm, list each rep's tasks that are overdue or due next week, and draft a friendly reminder for each person.")}

<h2>Month-end: the forecast</h2>
{say("Make a 1-page forecast for the owner: this month's sales vs target, next month's weighted pipeline by rep (using the probabilities in the Stage tab), top 3 deals to watch, and risks. Also make a 4-slide version.")}
<p>Wand builds it in Word and PowerPoint on your PC, or in Google Docs and Slides {F}.</p>
<div class="callout"><b>Check before it goes up the chain.</b> Wand's maths is in the spreadsheet where you can check it, but the forecast has your name on it. Read it, adjust the judgement calls, then send.</div>

<h2>Delegate with confidence</h2>
<ul>
<li><strong>Choose how independent Wand is:</strong> ask every step, ask before changes, or Full auto {F}.</li>
<li><strong>Approve from anywhere:</strong> when Wand needs your OK while you're with a customer, Telegram {F} shows Allow and Deny buttons.</li>
<li><strong>A log of every run:</strong> each automation keeps its history, so you can check its work.</li>
</ul>

<h2>Where to start</h2>
<p>Set up the morning briefing today. It only reads, so there's no risk, and within a week you'll know how much of your Monday you've got back.</p>
"""),

dict(
 slug="property-management", domain="Property management", icon="🏢",
 title="Wand for property managers: rent, repairs, renewals and owner reports",
 desc="How property managers use Wand to track rent, sort maintenance requests, schedule vendors, plan lease renewals, answer tenants and send monthly owner statements.",
 lead="Take a property manager looking after 60 units for a handful of owners. Rent, repairs, renewals and reports all live in spreadsheets, inboxes and calendars. Wand pulls them together and does the routine part.",
 card="Late-rent lists, repair requests, vendor scheduling, lease renewals and owner statements.",
 demo=dict(ask="Who's late on rent this month, and which leases end in the next 90 days?",
  steps=["Checked the Rent Roll sheet against this month's payments","Found 4 units with an unpaid balance","Listed 6 leases ending before March 31"],
  answer="4 units are late, totalling $5,350 (Unit 12B is the largest at $1,900). 6 leases end within 90 days. I've drafted renewal letters for the 4 tenants you marked as 'renew'."),
 body=f"""
<p>Picture a property manager with 60 units across eight buildings and five owners. The rent roll is a spreadsheet, repair requests arrive by email and text, vendors are booked by phone, and every owner expects a clean statement each month. None of it is complicated, and all of it needs doing on time, every time. That's a good job for an assistant.</p>

<h2>1. Know who's late, on the 5th of every month</h2>
{say("On the 5th of every month at 9am, compare the Rent Roll sheet with this month's payments and list every unit with an unpaid balance: tenant, amount and days late. Draft a polite reminder for each.")}
<p>That's an <strong>Automation</strong> {F}. You review the reminders, and nothing is sent until you say so.</p>
<div class="callout"><b>Formal notices are different.</b> Wand can draft a friendly reminder. Legal notices, like pay-or-quit notices and late fees, must follow your local landlord-tenant law, so use your approved forms and have them checked.</div>

<h2>2. Sort maintenance requests</h2>
<p>Paste in the requests from email or texts, or have them sent to Wand on Telegram {F}, and Wand logs each one.</p>
{say("Add these repair requests to the Maintenance sheet with unit, problem, urgency (emergency, soon or routine) and a suggested vendor from my Vendors tab. Flag anything involving water, gas, heat or electrical as urgent.")}

<h2>3. Schedule vendors and inspections</h2>
<p>With Google Calendar connected {F}, Wand can find time, put the visit on the calendar, and draft the notice to the tenant.</p>
{say("Book the plumber for Unit 4A's leak tomorrow morning if I'm free, add it to my calendar, and draft an entry notice for the tenant.")}

<h2>4. Plan lease renewals early</h2>
{say("List every lease ending in the next 90 days from the Leases sheet, with current rent and the suggested new rent at 3%. Draft a renewal offer letter for each one, using my Renewal template.")}
<p>Save your renewal letter as a <strong>Skill</strong> and every letter comes out in the same format, with the right terms.</p>

<h2>5. Answer tenant questions from your own documents</h2>
{say("Using only the House Rules doc for Maple Court, draft a reply to this tenant asking about parking for guests. If the doc doesn't say, tell me instead of guessing.")}

<h2>6. Owner statements without the late night</h2>
{say("Make November statements for each owner: rent collected, expenses from the Maintenance sheet, management fee at 8%, and net payout. One PDF per owner, plus a summary sheet.")}
<p>Wand builds them in Excel and Word on your PC, or in Google Sheets and Docs {F}, and saves them in <strong>Space</strong> so you can find them next month.</p>

<h2>Fair and careful</h2>
<ul>
<li><strong>Screening and listings:</strong> fair housing rules apply. Have Wand check listings for wording that could discriminate, and make tenant decisions yourself against your written criteria.</li>
<li><strong>Tenant data is personal data.</strong> Your files stay on your PC. The text Wand reads to do a task goes to the AI company you picked, under their terms. See our <a href="/privacy.html">Privacy Policy</a>.</li>
<li><strong>Money moves need you.</strong> Keep Wand on <em>Ask before changes</em> for anything that sends, pays or signs.</li>
</ul>

<h2>Where to start</h2>
<p>Run the late-rent check on last month. You already know the answer, so you'll see straight away whether Wand got it right, and next month it can run on its own.</p>
"""),
]
