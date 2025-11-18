# Upwork Proposal Template: Medium Complexity Job ($400-800)

**Use this template for:**
- Multi-source data aggregation
- Scheduled/automated report generation
- API integrations (authenticated, complex)
- Dashboard or web interface projects
- Projects requiring 3-5 days of work
- Clients with ongoing needs mentioned

---

## Template

**Subject Line Ideas:**
- "Automated solution for [their specific workflow] - 3-5 day delivery"
- "I've built this exact integration before - here's my approach"
- "End-to-end automation for [their process]"

---

### Opening Hook (2 sentences)

**Pattern:** [Acknowledge their workflow complexity] + [Position your systematic approach]

**Examples:**

**For multi-source aggregation:**
```
Manually combining data from multiple systems (Shopify, Google Analytics, and email campaigns) into a weekly executive report is exactly the kind of integration project I specialize in. I recently built a similar automation that pulls from 4 different sources and generates a 10-page PDF report - what used to take a team 4 hours now runs automatically every Monday morning.
```

**For API integration jobs:**
```
Integrating your CRM with your accounting system to automatically sync customer invoices requires careful error handling and data validation - I saw you mentioned concerns about duplicate entries. I've built several API-to-API integrations with exactly this challenge, using transaction logging to ensure zero duplicates and easy troubleshooting.
```

**For scheduled automation:**
```
Running reports manually every week is a workflow that should absolutely be automated to run on a schedule. I've built Python automation systems that handle data collection, processing, report generation, and email delivery - all running unattended on whatever schedule you need (daily, weekly, monthly).
```

---

### Understanding Section (4-5 sentences)

**Pattern:** Detailed requirement breakdown + Technical understanding + Question

**Template:**
```
FROM YOUR POST, I UNDERSTAND YOU NEED:

**Data Sources:**
→ [Source 1: specific system/format they mentioned]
→ [Source 2: specific system/format]
→ [Source 3: if applicable]

**Processing Requirements:**
→ [Transformation 1: e.g., "Combine sales data by product category"]
→ [Transformation 2: e.g., "Calculate month-over-month growth"]

**Output/Delivery:**
→ [Format: e.g., "PDF report with charts"]
→ [Frequency: e.g., "Automated weekly on Monday mornings"]
→ [Distribution: e.g., "Emailed to 5-person stakeholder list"]

**Key Challenge:** [The tricky part they mentioned or hinted at]

Is this understanding correct, or are there additional data sources or metrics I should account for?
```

**Example (Multi-Source Report):**
```
FROM YOUR POST, I UNDERSTAND YOU NEED:

**Data Sources:**
→ Shopify sales exports (CSV)
→ Google Analytics traffic data (via API)
→ Mailchimp campaign performance (via API)

**Processing Requirements:**
→ Combine all sources to show correlation between marketing spend and revenue
→ Calculate key metrics: conversion rate, customer acquisition cost, ROI by campaign
→ Track week-over-week trends

**Output/Delivery:**
→ Professional PDF report with executive summary and detailed charts
→ Automated to run every Monday at 6am
→ Emailed to your marketing team automatically

**Key Challenge:** Handling API rate limits and ensuring data from all 3 sources is from the same time period

Is this understanding correct, or are there additional metrics (like customer lifetime value or attribution) you want included?
```

---

### Approach Section (5-7 sentences)

**Pattern:** Phase breakdown + Technical specifics + Risk mitigation + Value-adds

**Template:**
```
HERE'S HOW I'D APPROACH THIS:

**PHASE 1: DATA COLLECTION ([X] days)**
1. [Specific approach for each data source - shows technical competence]
2. [How you'll handle authentication/credentials securely]
3. [Error handling strategy - what happens if API is down, file is missing, etc.]

**PHASE 2: DATA PROCESSING ([X] days)**
4. [Transformation logic with specific tools/libraries you'll use]
5. [Validation approach - how you ensure data quality]

**PHASE 3: OUTPUT & DELIVERY ([X] days)**
6. [Report generation or output format specifics]
7. [Scheduling/automation approach - cron, Task Scheduler, cloud service]
8. [Added value: logging, monitoring, alerting if something fails]

DELIVERABLES:
- [Primary deliverable: e.g., "Complete Python automation system"]
- [Secondary: e.g., "Scheduling setup with documentation"]
- [Tertiary: e.g., "Error notification system"]
- [Documentation: e.g., "Setup guide + troubleshooting playbook"]
- [Bonus: e.g., "Dashboard showing last run status"]

TIMELINE: [X] days from project start
- Day 1-2: Data collection and integration
- Day 3-4: Processing logic and testing
- Day 5: Output formatting, scheduling, and your review
```

**Example (API Integration Project):**
```
HERE'S HOW I'D APPROACH THIS:

**PHASE 1: API INTEGRATION (2 days)**
1. Set up authenticated connections to both your CRM (Salesforce) and accounting system (QuickBooks) using OAuth 2.0 for secure credential management
2. Build data extraction modules that handle pagination, rate limiting, and network errors gracefully
3. Implement transaction logging so every sync attempt is recorded with timestamp and status - makes troubleshooting much easier

**PHASE 2: DATA SYNCHRONIZATION (2 days)**
4. Create matching logic that identifies the same customer across both systems (by email, customer ID, or phone number depending on your data)
5. Build deduplication engine that detects if an invoice was already synced - uses unique transaction IDs to prevent duplicates
6. Validate data before writing: ensures invoice totals, dates, and customer info match expected formats

**PHASE 3: AUTOMATION & MONITORING (1 day)**
7. Set up scheduled sync (hourly, daily, or on-demand - your choice) with automated email alerts if any sync fails
8. Build admin dashboard showing last sync time, records processed, any errors encountered
9. Create rollback mechanism - if a sync goes wrong, we can undo it and fix the issue

DELIVERABLES:
- Complete Python sync system with all error handling
- Scheduling setup (can run on your server, cloud, or my hosted solution)
- Email notification system (alerts you to errors, sends success summary)
- Admin dashboard (web-based, shows sync history and stats)
- Documentation: setup guide, troubleshooting playbook, how to add new field mappings

TIMELINE: 5 days from project start
- Day 1-2: API integration and testing with sample data
- Day 3-4: Sync logic, deduplication, and validation
- Day 5: Scheduling, monitoring, documentation, and your review
```

---

### Credibility Section (3-4 sentences)

**For zero Upwork reviews - deep portfolio reference:**
```
I'm new to Upwork but not to this type of automation. My portfolio includes an automated report generator that aggregates data from multiple CSV sources, validates everything, generates professional PDFs with charts, and emails to stakeholders - the exact workflow pattern you need here. It reduced a 2.5-hour weekly process to 5 minutes. I also include comprehensive error handling and logging, which is critical for unattended automation.
```

**For 1-3 Upwork reviews - reviews + relevant project:**
```
My Upwork clients have rated me 5-stars with feedback like "[specific quote from review about automation or reliability]." I recently completed a [similar project type] for [client industry] that integrated [X] and [Y] systems - the client specifically praised my error handling and documentation. My automated report generator portfolio piece demonstrates my approach to multi-source data aggregation and professional reporting.
```

**For 4-10 Upwork reviews - track record emphasis:**
```
I've completed [X] automation projects on Upwork with 100% 5-star reviews. Recent clients have specifically mentioned my communication, attention to edge cases, and thorough documentation. One client said "[quote about reliability or ongoing support]." I've built integrations with [relevant APIs or systems] and focus on creating automation that runs reliably without constant supervision.
```

**For 10+ reviews - specialization positioning:**
```
I specialize in Python automation for operations and reporting workflows - [X] successful projects on Upwork with a 100% Job Success Score. My typical projects involve multi-source data integration, automated reporting, and scheduled workflows. Recent clients consistently highlight my error handling approach (one said "[quote]") and ability to handle complex data transformation requirements. I focus on building automation that works reliably in production, not just in demos.
```

---

### Closing (3 sentences)

**Pattern:** Show preparation + Offer options + Assume partnership

**Template:**
```
NEXT STEP: I'd like to [specific preparation step that shows seriousness - e.g., "see sample data exports" or "review your API documentation" or "understand your current manual workflow"]. Would you prefer to [Option A: call/screenshare] or [Option B: exchange details via message]?

I typically start projects with a brief discovery phase to ensure I understand all edge cases - this prevents scope creep and ensures you get exactly what you need on the first delivery.

Looking forward to eliminating this [X]-hour manual process for your team.
```

**Examples:**

**For API integration:**
```
NEXT STEP: I'd like to review the API documentation for both systems to confirm field mappings and understand any rate limits or restrictions. Would you prefer a quick 15-minute screenshare where you walk me through your current manual process, or should I send you a detailed questionnaire about the data mapping?

I typically start API projects with a discovery phase (day 1) where I connect to both systems with test credentials and verify data access - this prevents surprises mid-project.

Looking forward to automating your invoice sync process and eliminating manual data entry errors.
```

**For report automation:**
```
NEXT STEP: I'd like to see sample data from each of your sources (Shopify, Analytics, Mailchimp) and a mockup or example of your ideal report format. Would you prefer a 20-minute call to discuss the metrics that matter most, or should I send you a template showing what information I need?

I typically start reporting projects by building a prototype with your data first (day 1-2) so you can give feedback on the format before I build all the automation - ensures we're aligned on what "success" looks like.

Looking forward to delivering your automated Monday morning reports and giving your team their weekends back.
```

---

## Complete Example Proposal (Multi-Source Report Automation)

**Job Posting:** "Need automated system to pull sales data from Shopify, website traffic from Google Analytics, and email campaign data from Mailchimp, then generate weekly PDF report. Currently takes our team 4 hours every Monday. Budget $600-800."

---

**Your Proposal:**

Manually combining data from multiple systems (Shopify, Google Analytics, and Mailchimp) into a weekly executive report is exactly the kind of integration project I specialize in. I recently built a similar automation that pulls from 4 different sources and generates a 10-page PDF report - what used to take a team 4 hours now runs automatically every Monday morning.

FROM YOUR POST, I UNDERSTAND YOU NEED:

**Data Sources:**
→ Shopify sales exports (CSV or API)
→ Google Analytics traffic data (via API)
→ Mailchimp campaign performance (via API)

**Processing Requirements:**
→ Combine all sources to show correlation between marketing spend and revenue
→ Calculate key metrics: conversion rate, customer acquisition cost, ROI by campaign
→ Track week-over-week trends

**Output/Delivery:**
→ Professional PDF report with executive summary and detailed charts
→ Automated to run every Monday morning
→ Emailed to your marketing team automatically

**Key Challenge:** Ensuring data from all 3 sources covers the exact same date range, and handling API rate limits

Is this understanding correct, or are there additional metrics (like customer lifetime value or attribution analysis) you want included?

HERE'S HOW I'D APPROACH THIS:

**PHASE 1: API INTEGRATION (2 days)**
1. Set up authenticated connections to all 3 platforms - Shopify Admin API, Google Analytics 4 API, and Mailchimp Marketing API
2. Build data extraction modules that automatically pull last 7 days of data (or custom date range) with proper error handling if any API is temporarily down
3. Implement smart retry logic and caching - if one API is slow/down, it doesn't block the others

**PHASE 2: DATA PROCESSING (2 days)**
4. Create unified data model that combines sales, traffic, and campaign data - joins on date/time to show correlations
5. Calculate all your key metrics: conversion rates, CAC, ROI per campaign, week-over-week growth
6. Validate data quality - flags any anomalies (sudden traffic spikes, missing campaign data, etc.) in the report

**PHASE 3: REPORT GENERATION & AUTOMATION (1 day)**
7. Generate professional PDF report with your branding: executive summary, metric tables, trend charts (bar, line, pie as appropriate)
8. Set up Monday 6am scheduled run (using cloud scheduler or your preferred hosting)
9. Email automation with the PDF attached - includes summary in email body so execs can see highlights without opening attachment

DELIVERABLES:
- Complete Python automation system pulling from all 3 sources
- Professional PDF report template (customizable: your logo, colors, metric preferences)
- Cloud scheduling setup (Google Cloud, AWS, or Azure - your choice) OR setup instructions for your server
- Email delivery system with stakeholder list management
- Error notification system (alerts you if data pull fails, with diagnostic info)
- Documentation: setup guide, how to modify date ranges, how to add new metrics

TIMELINE: 5 days from project start
- Day 1-2: API integration and testing with your live data
- Day 3-4: Data processing, metric calculation, and validation logic
- Day 5: PDF generation, scheduling setup, email automation, and your final review

I'm new to Upwork but not to this type of automation. My portfolio includes an automated report generator that aggregates data from multiple CSV sources, validates everything, generates professional PDFs with charts, and emails to stakeholders - the exact workflow pattern you need here. It reduced a 2.5-hour weekly process to 5 minutes. I also include comprehensive error handling and logging, which is critical for unattended automation.

NEXT STEP: I'd like to see sample data from each of your sources (Shopify, Analytics, Mailchimp) and understand which metrics matter most to your team. Would you prefer a 20-minute call to discuss your ideal report format, or should I send you a questionnaire about the specific data points and visualizations you want?

I typically start reporting projects by building a prototype with your data first (day 1-2) so you can give feedback on the format before I build all the automation - ensures we're aligned on what "success" looks like.

Looking forward to delivering your automated Monday morning reports and giving your team their weekends back.

---

## Customization Checklist

Before sending ANY proposal, customize these elements:

- [ ] **Opening hook** - Reference their specific systems/workflow complexity
- [ ] **Data sources** - List their exact tools (Shopify, Salesforce, etc.)
- [ ] **Processing requirements** - Use their language for metrics/transformations
- [ ] **Approach phases** - Adjust timeline based on their urgency/complexity
- [ ] **Deliverables** - Match their must-haves + add valuable bonuses
- [ ] **Credibility** - Match your current review count stage
- [ ] **Closing** - Ask for specific materials that show you understand scope
- [ ] **Proofread** - Zero typos, professional tone throughout

---

## Pricing Guidance for Medium Jobs

**Job Scope Estimation:**
- **12-20 hours of work** → Bid $500-650 (jobs 1-3)
- **20-30 hours of work** → Bid $650-900 (jobs 1-3)
- **30-40 hours of work** → Bid $900-1200 (jobs 4+)

**Pricing Strategy by Stage:**

**Jobs 1-3 (Building Reviews):**
- Calculate hours × $40/hr
- Reduce by 15% to win competitive bids
- Don't go below $400 (looks cheap)

**Jobs 4-10 (Establishing Track Record):**
- Calculate hours × $50/hr
- Bid at calculated rate (no discount)
- Emphasize track record and reliability

**Jobs 10+ (Premium Positioning):**
- Calculate hours × $60-75/hr
- Add 10-20% for complex integrations or urgent timelines
- Focus on value delivered, not just hours

**Milestone Structure for $400-800 Jobs:**
- Milestone 1 (40%): API integration and data extraction tested
- Milestone 2 (40%): Processing logic and output generation complete
- Milestone 3 (20%): Scheduling, documentation, final delivery

**Why this works:**
- Client sees progress before full payment
- You get paid for major phases
- Reduces scope creep (milestones define deliverables)

---

## When to Use This Template

**PERFECT FOR:**
- Multi-source data aggregation and reporting
- API integrations (authenticated, complex data mapping)
- Scheduled automation (daily/weekly/monthly runs)
- Projects requiring 3-5 days of focused work
- Clients with ongoing needs (good retainer potential)
- Web scraping projects (moderate complexity)
- Database-to-database sync workflows
- Notification/alerting systems

**NOT SUITABLE FOR:**
- Simple one-off scripts (use Simple template)
- Projects requiring ongoing part-time support (use Retainer template)
- Machine learning or AI projects (wrong niche)
- Projects with vague/changing requirements (too risky)
- Projects requiring 24/7 on-call support (negotiate separately)

---

## Technical Confidence Signals to Include

**For API Integration Jobs:**
- Mention specific auth method (OAuth 2.0, API keys, JWT)
- Reference rate limiting and pagination handling
- Discuss error recovery and retry logic

**For Reporting Jobs:**
- Name specific libraries (pandas, matplotlib, reportlab)
- Mention resolution specs (300 DPI for charts)
- Discuss templating approach (jinja2, custom)

**For Scheduling Jobs:**
- Specify platform (cron, Task Scheduler, cloud scheduler)
- Mention monitoring and alerting
- Discuss logs and troubleshooting approach

**Why this matters:**
- Separates you from "script kiddies" who claim they can do anything
- Shows you've done this before
- Gives client confidence you understand the challenges

---

## Red Flags to Address Proactively

**If job mentions:**

**"Previous developer disappeared mid-project"**
→ Address: "I provide daily progress updates and commit code to a shared repository so you always have access, even if I get hit by a bus."

**"Need it done ASAP"**
→ Address: "I can deliver in [X] days. To ensure quality, I'll need [specific requirements]. If you need it faster, I can deliver a working MVP in [X-2] days and enhance it in a phase 2."

**"Budget is tight"**
→ Address: "I've structured this as 3 milestones. We can start with Milestone 1 (core integration) for $[X], and you can decide whether to continue to Milestones 2-3 based on results."

**"Had bad experience with freelancers before"**
→ Address: "I understand the concern. I provide [specific practices: daily updates, shared repository, milestone-based delivery, detailed documentation]. You're in control at every phase."

---

## Following Up on Non-Responses

**If no response in 48 hours:**

**Option 1: Soft Follow-Up**
```
Hi [Name],

Following up on my proposal. I started outlining the API integration approach for your Shopify/Analytics/Mailchimp reporting project and had a few technical questions:

1. [Specific technical question that shows you're already thinking about their project]
2. [Another specific question]

Happy to discuss on a quick call if that's easier. Let me know if you're still considering proposals or if you've already selected someone.

Thanks,
[Your Name]
```

**Option 2: Value-Add Follow-Up**
```
Hi [Name],

I was thinking about your reporting automation project and realized there's an additional optimization we could include: [specific value-add related to their project].

This would [specific benefit] without adding complexity to the timeline.

Still interested in working together on this - let me know if you'd like to discuss.

Thanks,
[Your Name]
```

**Don't follow up more than once.** If they don't respond to follow-up, move on.

---

## Converting Interviews to Jobs

**When client invites you to interview:**

**Message Template:**
```
Hi [Name],

Thanks for the interview invitation! I'm excited about automating your [specific workflow].

Before our call, I'd like to review:
→ [Specific item 1: e.g., "Sample data from your current exports"]
→ [Specific item 2: e.g., "Example of your ideal report format"]

This will help me give you a more accurate timeline and catch any edge cases upfront.

I'm available [Day 1] at [Time 1], [Time 2], or [Day 2] at [Time 3]. Which works best for you?

Looking forward to discussing this,
[Your Name]
```

**During the call:**
1. Let them talk first (understand their pain)
2. Ask clarifying questions (shows you're thinking about edge cases)
3. Repeat back your understanding (confirms you get it)
4. Walk through your approach at high level (demonstrates competence)
5. Discuss timeline and milestones (sets expectations)
6. Ask: "What questions do you have for me?"
7. Close: "Based on what we discussed, I'm confident I can deliver this in [X] days. Should I send over a formal proposal with milestones?"

---

**END OF TEMPLATE**
