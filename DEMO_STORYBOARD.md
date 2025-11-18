# Demo Video Storyboard & Screenshot Plan
**Purpose:** 60-90 second walkthrough video for Upwork portfolio
**Target Audience:** Non-technical business users who need automated reporting
**Key Message:** "Transform 2.5 hours of manual work into 5 minutes with one command"

---

## Stock Footage & Capture System

| Scene | Visual Need | Footage Source | Notes |
| --- | --- | --- | --- |
| 1 | Pain-point montage (messy spreadsheets + stressed operator) | Download B-roll from Storyblocks or Pexels (keywords: "overwhelmed worker computer", "messy office desk") | Match lighting and add color overlay for brand consistency. Keep duration ~7 seconds before the split-screen overlay appears. |
| 2A | Input data walkthrough | **Screen capture** (Finder/Explorer and CSV preview) | Record with OBS/ScreenFlow at 1080p. Move cursor slowly so file names stay legible. |
| 2B–2C | Command run + PDF showcase | **Screen capture** | Capture entire terminal/PDF session in one 60 fps take to allow easy speed ramps in editing. |
| 3 | Before/after comparison overlay | Stock abstract background loop (keywords: "modern tech background looping") | Place animated metrics and time-savings text over this loop for consistency. |
| 4 | Feature call-to-action montage | Blend terminal capture with short collaboration B-roll (keywords: "team reviewing dashboard") | Alternate 1-second stock clips between each terminal snippet to imply scale and collaboration. |

Store all licensed clips under `portfolio-1-report-generator/demo_assets/stock/` with identifiers like `S1_stress-worker.mp4` so the editing timeline references remain stable across future projects.

---

## Video Script (60-90 seconds)

### Scene 1: The Problem (0:00-0:15, ~15 seconds)
**Visual:** Split screen - left shows messy Excel spreadsheet with manual data entry, right shows stressed person at computer
**Stock Footage Note:** Use the stress-related clip listed in the system table, then overlay the spreadsheet screenshot on the opposite side to create the split.
**Narration:**
*"Operations teams waste hours every week manually compiling reports from multiple data sources. Copying data, creating charts, formatting documents - it's tedious, error-prone, and doesn't scale."*

**Screenshot Needed:**
- Before: Messy spreadsheet with manual calculations

---

### Scene 2: The Solution Demo (0:15-0:60, ~45 seconds)

#### Part A: Show the Input Data (0:15-0:25)
**Visual:** Finder/Explorer walkthrough showing project structure and CSV inputs
**Capture Method:** Live screen capture (per requirement) covering Finder and a quick CSV preview in one recording.
**Narration:**
*"With this automated report generator, you simply place your CSV files in a folder..."*

**Actions:**
1. Show Finder/Explorer with `sample_data/` folder open
2. Highlight three CSV files: sales_data.csv, customer_data.csv, inventory_data.csv
3. Quick peek inside one CSV file (Excel or text editor) - show it's just normal CSV data

**Screenshots Needed:**
- Folder view with CSV files
- CSV file content preview (clean, formatted data)

#### Part B: Run the Command (0:25-0:35)
**Visual:** Terminal with command execution
**Narration:**
*"...and run one simple command."*

**Actions:**
1. Show terminal
2. Type command: `python3 report_generator.py --data-dir sample_data --output-dir output`
3. Press Enter
4. Show progress output scrolling:
   ```
   Step 1: Aggregating data from CSV files...
   Step 2: Generating charts...
   Step 3: Generating PDF report...
   REPORT GENERATION COMPLETED SUCCESSFULLY
   ```

**Screenshots Needed:**
- Clean terminal with command
- Progress output showing steps completing

#### Part C: Show the Output (0:35-0:60)
**Visual:** Open the generated PDF report
**Narration:**
*"In seconds, you get a professional PDF report with aggregated metrics, visual charts, and actionable alerts - ready to email to stakeholders."*

**Actions:**
1. Open `output/` folder - show generated files:
   - business_report_*.pdf
   - revenue_by_region.png
   - revenue_by_product.png
   - daily_trend.png

2. Open the PDF report and scroll through sections:
   - Title page with date
   - Executive summary paragraph
   - Sales performance table with metrics
   - Revenue by region bar chart
   - Revenue by product pie chart
   - Daily revenue trend line chart
   - Customer metrics table
   - Inventory status table
   - Low stock alerts table (in red)

3. Highlight key features:
   - Professional formatting
   - Automatic calculations
   - Visual charts embedded
   - Color-coded alerts

**Screenshots Needed:**
- Output folder with all generated files
- PDF report cover page
- Sales performance section with table
- Revenue by region chart
- Revenue by product chart
- Daily trend chart
- Low stock alerts (red table)

---

### Scene 3: The Result (0:60-0:75, ~15 seconds)
**Visual:** Side-by-side comparison or simple text overlay
**Stock Footage Note:** Use looping abstract footage as the background, optionally adding a brief "relieved professional" clip before the metric overlay.
**Narration:**
*"What used to take 2 and a half hours now takes 5 minutes. Zero manual errors, consistent formatting, and it scales effortlessly as your data grows."*

**On-screen Text:**
```
Before: 2.5 hours of manual work
After:  5 minutes (one command)

97% time savings
```

**Screenshots Needed:**
- Before/After comparison graphic

---

### Scene 4: Call to Action (0:75-0:90, ~15 seconds)
**Visual:** Terminal showing additional features
**Stock Footage Note:** Alternate between terminal segments and 1-second team collaboration clips to reinforce the business context without requiring new filming.
**Narration:**
*"Schedule it to run automatically, send reports via email, or customize it for your specific needs. See the documentation for more."*

**Actions:**
1. Quick flash of additional commands:
   ```bash
   # Send via email
   python3 report_generator.py --email

   # JSON logging for monitoring
   python3 report_generator.py --log-format json

   # Run tests to verify everything works
   pytest tests/
   ```

2. End screen with:
   - GitHub repository link
   - "Available for custom implementations"
   - Contact information

**Screenshots Needed:**
- Terminal showing email command
- Terminal showing JSON logging flag output
- Test suite passing (29 passed in <2s)

---

## Screenshot Checklist

### Must-Have Screenshots (for video and portfolio)

#### Input/Setup (3 screenshots)
- [ ] **CSV_FILES_FOLDER**: Finder/Explorer view of sample_data/ with 3 CSV files
- [ ] **CSV_PREVIEW**: Excel or text editor showing sales_data.csv content (clean, formatted)
- [ ] **PROJECT_STRUCTURE**: VS Code or file tree showing project organization

#### Execution (2 screenshots)
- [ ] **TERMINAL_COMMAND**: Clean terminal showing `python3 report_generator.py --data-dir sample_data --output-dir output` command
- [ ] **PROGRESS_OUTPUT**: Terminal showing completion with all steps successful

#### Output - PDF Report (7 screenshots)
- [ ] **PDF_COVER**: First page with title "Business Operations Report" and generation date
- [ ] **EXECUTIVE_SUMMARY**: Summary paragraph with date range and key figures
- [ ] **SALES_TABLE**: Sales Performance table with formatted numbers ($48,420.00, etc.)
- [ ] **REVENUE_BY_REGION**: Bar chart showing regional breakdown
- [ ] **REVENUE_BY_PRODUCT**: Pie chart with product distribution
- [ ] **DAILY_TREND**: Line chart with daily revenue trend
- [ ] **LOW_STOCK_ALERTS**: Red alert table highlighting inventory issues

#### Output - Generated Files (1 screenshot)
- [ ] **OUTPUT_FOLDER**: Finder/Explorer showing all generated files (PDF + 3 PNGs)

#### Features (3 screenshots)
- [ ] **EMAIL_FEATURE**: Terminal showing email command
- [ ] **JSON_LOGGING**: Terminal showing JSON log output
- [ ] **TEST_SUITE**: Terminal showing pytest results (29 passed)

#### Before/After (1 screenshot)
- [ ] **COMPARISON_GRAPHIC**: Visual showing time savings (2.5hr → 5min, 97%)

---

## Video Production Checklist

### Pre-Production
- [ ] Prepare clean sample data (no proprietary/sensitive info)
- [ ] Reset output directory (fresh start for demo)
- [ ] Clear terminal history
- [ ] Set terminal font size large enough for recording (18-20pt)
- [ ] Choose color scheme with good contrast
- [ ] Close unnecessary applications
- [ ] Disable notifications

### Production
- [ ] Record in 1920x1080 (Full HD) or 1280x720 (HD)
- [ ] Use screen recording software (QuickTime, OBS, Loom)
- [ ] Record narration separately for clean audio
- [ ] Keep cursor movements smooth and deliberate
- [ ] Pause 2-3 seconds on important screens
- [ ] Record extra footage for B-roll

### Post-Production
- [ ] Trim dead space and mistakes
- [ ] Add narration audio track
- [ ] Add background music (subtle, not distracting)
- [ ] Add text overlays for key points
- [ ] Add zooms for small text (make readable)
- [ ] Add captions/subtitles (accessibility + silent viewing)
- [ ] Export as MP4 (H.264 codec, 1080p)
- [ ] Keep file size under 100MB for Upwork upload

---

## Automated Demo Generation Framework

To keep future demos (Portfolio Projects 2 and 3) consistent and low-effort, build a repeatable automation pipeline. The framework below uses lightweight Python scripts and OBS automation so any scenario that mirrors this storyboard can be reproduced with one command.

### Folder Structure
```
portfolio-1-report-generator/
  demo_automation/
    config/
      project1.yml
      project2.yml
      project3.yml
    scripts/
      prep_environment.py
      capture_cli.py
      capture_finder.py
      compile_timeline.py
    templates/
      motion_graphics/
      lower_thirds/
```

### Workflow
1. **Configuration:** Each `config/*.yml` defines scenes, required assets (stock IDs, screen actions), commands to run, and output paths. Example keys: `scene_id`, `capture_type`, `command`, `finder_path`, `stock_clip`.
2. **Environment Prep (`prep_environment.py`):** Clears/creates `output/`, resets sample data, and ensures dependencies are installed. The script should wrap the documented CLI commands so every run is deterministic.
3. **Automated Screen Capture:**
   - `capture_cli.py` invokes the storyboard command via `pexpect` or `script` to record terminal output plus timestamps. The script also triggers OBS via obs-websocket to start/stop recording the terminal display.
   - `capture_finder.py` uses `pyautogui` (or AppleScript on macOS) to open Finder, navigate to the configured folder, and pause so OBS can capture without manual clicks.
4. **Stock Footage Injection:** The YAML config lists which stock clips correspond to each scene. `compile_timeline.py` verifies the files exist under `demo_assets/stock/` and inserts them as placeholders in the edit decision list (EDL).
5. **Automated Assembly:** Generate a `.json` timeline (for Descript, Premiere, or Resolve) or a simple FFMPEG concat script. Example: `python demo_automation/scripts/compile_timeline.py --config config/project1.yml --output timeline.xml`.
6. **Narration Placeholder:** Auto-export an AI voiceover script using the narration text above (stored in `templates/narration/sceneX.txt`). This can feed ElevenLabs or Amazon Polly for first pass; final recording can overwrite later.
7. **Single Command Execution:** Wrap everything with `make demo-video PROJECT=portfolio1` (Makefile) or `python demo_automation/run.py --project portfolio1 --video out/demos/portfolio1.mp4`. This command orchestrates prep, capture, footage validation, and timeline export.

### Benefits
- **Reusability:** Only the YAML config and narration text need edits for Projects 2+3.
- **Consistency:** Ensures every demo features the same pacing, overlays, and command output.
- **Auditability:** Each automated run logs the Git commit, command output, and generated artifacts for compliance reviews.

Document this pipeline in `README.md` and `DEMO_STORYBOARD.md` updates whenever new scenes or commands are added so onboarding editors can trigger the automation without prior context.

---

## Alternative: Screenshot-Based Demo (If Video Too Complex)

If video production is too time-consuming, create a slideshow-style demo:

### Slide Deck Structure (10-12 slides)

1. **Title Slide**: "Automated Report Generator - Portfolio Demo"
2. **Problem Slide**: Manual reporting pain points (bullet points + image)
3. **Solution Overview**: What the tool does (bullet points)
4. **Input Data**: Screenshot of CSV files
5. **Execution**: Screenshot of terminal command + output
6. **Output Overview**: Screenshot of generated files
7. **PDF Report - Page 1**: Cover and executive summary
8. **PDF Report - Page 2**: Sales metrics and charts
9. **PDF Report - Page 3**: Alerts and inventory
10. **Technical Highlights**: Test coverage, logging features
11. **Results**: Before/after comparison
12. **Call to Action**: Links and contact info

**Export as:**
- PDF slideshow (for sharing)
- Animated GIF (for quick preview - use LICEcap or Gifski)
- Image carousel for Upwork portfolio

---

## Key Messaging Points

### For Each Screenshot/Scene, Emphasize:

1. **Simplicity**: One command, no configuration needed
2. **Speed**: Seconds instead of hours
3. **Professional Output**: Publication-ready PDF reports
4. **Reliability**: Comprehensive test coverage (29 tests, 73%)
5. **Error Handling**: Helpful validation messages
6. **Flexibility**: Email integration, JSON logging, customizable

### Avoid Showing:
- Code implementation details (too technical for demo)
- Long waiting times (trim or speed up)
- Errors or failures (unless demonstrating error handling)
- Sensitive/proprietary data
- Messy file organization

---

## Accessibility Considerations

- **Captions**: Add subtitles for all narration
- **Color Contrast**: Ensure charts/tables readable in black & white
- **Font Size**: Keep all text large enough to read on mobile
- **Audio Description**: Narration should describe visual elements
- **Keyboard Navigation**: If showing UI, demonstrate keyboard shortcuts

---

## File Naming Convention

When capturing screenshots, use this naming:
```
demo_01_csv_files_folder.png
demo_02_csv_preview.png
demo_03_terminal_command.png
demo_04_progress_output.png
demo_05_pdf_cover.png
demo_06_sales_table.png
demo_07_chart_revenue_region.png
demo_08_chart_revenue_product.png
demo_09_chart_daily_trend.png
demo_10_low_stock_alerts.png
demo_11_output_folder.png
demo_12_email_feature.png
demo_13_json_logging.png
demo_14_test_suite.png
demo_15_comparison_graphic.png
```

Store in: `demo_assets/screenshots/`

---

## Next Steps (Thursday Tasks)

1. Capture all screenshots following checklist
2. Record video using this storyboard
3. Edit video with narration and effects
4. Create thumbnail image for video
5. Upload to YouTube (unlisted) or Vimeo
6. Add video link to PORTFOLIO.md
7. Update README with demo video embed

---

**END OF DEMO STORYBOARD**
