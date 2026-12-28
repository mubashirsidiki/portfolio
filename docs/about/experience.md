[← Back to Home](../index.md)

# Experience

*A quick, honest look at what I've actually built, shipped, and learned across startups, cloud consulting, and teaching.*

## Work Experience

<div class="exp-header">
  <img class="exp-logo" src="../../assets/images/about/orgs/mindorbi.jpg" alt="MindOrbi logo">
  <div class="exp-meta">
    <div class="exp-company"><a href="https://www.linkedin.com/company/mindorbi/posts/" target="_blank">MindOrbi</a></div>
    <div class="exp-role">AI Product Engineer</div>
    <div class="exp-date">Oct 2025 - Present</div>
  </div>
</div>

<ul class="exp-list">
  <li><strong>AI Product Leadership</strong>: I've led three AI products here, WorkApply, Vera Voice, and an AI Tennis Analysis platform, covering job discovery, voice automation, recommendations, and sports computer vision.</li>
</ul>

<div class="exp-group">Across All Three Products</div>
<ul class="exp-list">
  <li><strong>Observability, Evals &amp; Cost Tracking</strong>: Used Opik for LLM tracing and evaluation alongside <a href="https://github.com/promptfoo/promptfoo" target="_blank">Promptfoo</a> for automated LLM evals and red teaming across all three products. For cost tracking, I built custom endpoints backed by a database and a simple monitoring dashboard so we always knew what every call cost.</li>
  <li><strong>Log Monitoring</strong>: Initially set up monitoring and traceability with Grafana and Loki, later moving to Dozzle for simpler live container log viewing and operational visibility.</li>
</ul>

<div class="exp-group">WorkApply</div>
<ul class="exp-list">
  <li><strong>Job Intelligence Pipeline</strong>: Built the pipeline that scraped job listings, saved them to the database, and used an LLM to pull out structured fields that simple regex or rule-based parsing kept getting wrong.</li>
  <li><strong>Custom Model Training &amp; Self-Hosting</strong>: Once API bills and rate limits started hurting, we trained our own custom model using data from stronger existing models and hosted it on a remote server. Saved real money and got rid of rate-limit headaches.</li>
  <li><strong>Recommendation &amp; Reranking</strong>: Built the personalized recommendation flow from onboarding and resume data: vector-based semantic retrieval first, then reranking with embeddings and similarity scoring so results felt genuinely relevant, not just keyword matches.</li>
</ul>

<div class="exp-group">Vera Voice</div>
<ul class="exp-list">
  <li><strong>Voice Intake Automation</strong>: Built a Twilio and LiveKit voice assistant for dental clinics that handled multiple inbound calls at the same time.</li>
  <li><strong>Real-Time Tool Calling &amp; Caller Memory</strong>: Wired up live tool calling so the agent could fetch real-time data, route workflows, and even end calls on its own, while remembering patient history from past calls.</li>
  <li><strong>Call Classification &amp; Human-in-the-Loop Escalation</strong>: Logged every call into a structured table (patient name, department, category, spam flag, duration, booking date, summary, and full transcript) and flagged edge cases on the dashboard so a human rep could call the patient back.</li>
</ul>

<div class="exp-group">AI Tennis Analysis &amp; Tactical Tracking</div>
<ul class="exp-list">
  <li><strong>End-to-End Computer Vision Pipeline</strong>: Built a streaming analytics pipeline for broadcast footage using YOLO for player tracking, TrackNet V2 and fine-tuned YOLO for the ball, 14-keypoint court pose estimation, and a CatBoost model for bounce detection.</li>
  <li><strong>Player Re-ID &amp; 2D Court Projection</strong>: Added SigLIP 2 appearance embeddings so players stay tracked through side switches, plus homography-based 2D Mini-Court projection and Savitzky-Golay smoothing to keep trajectories clean over full rallies.</li>
  <li><strong>Tactical Analytics &amp; Broadcast Overlays</strong>: Wrote a geometric rule engine for serve precision, depth zones, and lateral targets, automatically outputting annotated match videos, shot charts, speed stats, and CSV/JSON event logs.</li>
</ul>

<hr class="exp-divider">

<div class="exp-header">
  <img class="exp-logo" src="../../assets/images/about/orgs/mazikglobal.png" alt="Mazik Global logo">
  <div class="exp-meta">
    <div class="exp-company"><a href="https://quisitive.com/" target="_blank">Mazik Global (a Quisitive company)</a></div>
    <div class="exp-role">Senior Solution Engineer</div>
    <div class="exp-date">Jan 2025 - Oct 2025 · Microsoft Partner specializing in Azure cloud solutions</div>
  </div>
</div>

<ul class="exp-list">
  <li><strong>API Development &amp; Microservices</strong>: Built scalable backend APIs and microservices on Microsoft Azure for client web and cloud apps.</li>
  <li><strong>Azure AI Integration</strong>: Shipped AI workflows using Azure AI Foundry, OpenAI models, AI Search, Document Intelligence, Language Service, and Video Indexer.</li>
  <li><strong>Infrastructure as Code &amp; CI/CD</strong>: Automated cloud setup and one-click deployments across Dev, UAT, and Production with Terraform, Bicep, and GitHub Actions (Web Apps and Function Apps). Saved the team from repeating painful manual setups.</li>
  <li><strong>Data Engineering (Microsoft Fabric)</strong>: Built a Medallion architecture pipeline on OneLake using dynamic Fabric Data Factory ETL, PySpark transformations, dimensional modeling, Delta Parquet tables with shortcuts, API ingestion, and CI/CD for data workflows.</li>
  <li><strong>Observability, Evals &amp; Cost Tracking</strong>: Kept an eye on production health, LLM quality, and spend using Azure Monitor, Application Insights, Azure AI Foundry (tracing &amp; evaluation), and Azure Cost Management, plus per-call cost tracking so there were no surprise bills.</li>
</ul>

<hr class="exp-divider">

<div class="exp-header">
  <img class="exp-logo" src="../../assets/images/about/orgs/seedinov.png" alt="Seedinov logo">
  <div class="exp-meta">
    <div class="exp-company"><a href="https://www.seedinov.com/" target="_blank">SeedInov</a></div>
    <div class="exp-role">Lead AI/ML Engineer (2024 - 2025) · AI/ML Engineer (2023 - 2024)</div>
  </div>
</div>

<ul class="exp-list">
  <li><strong>AI Research &amp; Development</strong>: Took AI projects from rough research ideas through architecture tuning all the way into production.</li>
  <li><strong>Team Leadership</strong>: Grew into leading a team of AI developers across multiple client builds, reviewing code, unblocking issues, and owning delivery.</li>
  <li><strong>Computer Vision</strong>: Built custom object detection and image processing pipelines with OpenCV, YOLO, and Ultralytics.</li>
  <li><strong>Generative AI</strong>: Worked with both closed-source models (OpenAI, Claude, Gemini APIs) and open-source local models (Llama, DeepSeek), ran fine-tuning and custom training jobs, and built DreamBooth image generation flows.</li>
  <li><strong>Backend &amp; APIs</strong>: Shipped REST APIs and microservices for web and mobile apps, covering database optimization, ORMs, auth, DTOs, Redis/FastAPI state management, rate limiting, and security basics.</li>
  <li><strong>Workflow Automation</strong>: Built n8n flows to kill repetitive manual coordination inside the team.</li>
  <li><strong>Cloud &amp; Deployment</strong>: Handled AWS (EC2, S3), Nginx reverse proxies, and Docker deployments.</li>
  <li><strong>Observability, Evals &amp; Cost Tracking</strong>: Built lightweight monitoring endpoints, hooked up Grafana/Loki, LangSmith, and <a href="https://github.com/promptfoo/promptfoo" target="_blank">Promptfoo</a> (for automated LLM evals and red teaming), and wrote custom per-call cost tracking across client projects.</li>
</ul>

<hr class="exp-divider">

## Teaching Experience

<div class="exp-header">
  <img class="exp-logo" src="../../assets/images/about/orgs/techmazone.png" alt="TechmaZone logo">
  <div class="exp-meta">
    <div class="exp-company"><a href="https://www.techmazone.com/" target="_blank">TechmaZone</a></div>
    <div class="exp-role">Data Science Trainer</div>
    <div class="exp-date">2022 - 2023</div>
  </div>
</div>

<ul class="exp-list">
  <li><strong>Student-to-Instructor Journey</strong>: Actually started here as a student taking a 1-year course. Based on how I performed, I moved up to checking assignments with the lead teacher, then teaching assistant, and eventually main instructor for beginner to mid-level cohorts.</li>
  <li><strong>Curriculum &amp; Delivery</strong>: Designed and taught the "Applied Data Science with Python" program covering Python, databases, data analysis, exploratory data analysis (EDA), data visualization, and data science.</li>
  <li><strong>Hands-On Practice</strong>: Focused on practical classes, assignments, and real feedback so students learned by building instead of just memorizing slides.</li>
  <li><strong>Mentorship &amp; Recognition</strong>: Ran doubt-clearing sessions and career chats, and ended up winning Best Data Science Trainer of the Year.</li>
</ul>

<hr class="exp-divider">

## Leadership &amp; Professional Development Fellowship

<div class="exp-header">
  <img class="exp-logo" src="../../assets/images/community-work/amal-academy-logo.jpg" alt="Amal Academy logo">
  <div class="exp-meta">
    <div class="exp-company"><a href="https://www.amalacademy.org/" target="_blank">Amal Academy</a></div>
    <div class="exp-role">Career-Prep Fellow</div>
    <div class="exp-date">July 2022 - October 2022</div>
  </div>
</div>

<ul class="exp-list">
  <li><strong>Selection &amp; Training</strong>: Got picked out of 5,200+ applicants for a fellowship founded by Stanford MBA grads Benje Williams and Kunal Chawla (backed by Stanford University, UNDP, and PepsiCo), finishing 150+ hours of training in communication, leadership, and career readiness.</li>
  <li><strong>Practical Projects</strong>: Practiced interviewing, pitching, and networking through mock interviews, group presentations, and real-world scenarios with fellows from all over Pakistan.</li>
  <li><strong>Community Capstone</strong>: Led a social action project in underserved communities in Karachi with the Imtiaz Naqvi Foundation, running interactive learning sessions and handing out stationery kits and snacks to over 50 kids.</li>
</ul>
