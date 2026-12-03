"""
Management command to generate clean, copyright-free course cover images
and seed outcome-focused Tech & Specialist programmes (plus enrich existing courses
with public curriculum_modules, tools_stack, and target_role).
"""
from datetime import date, timedelta
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
from django.conf import settings
from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand
from courses.models import Cohort, Course


def _load_font(size: int, bold: bool = False):
    candidates = [
        "C:/Windows/Fonts/segoeui.ttf" if not bold else "C:/Windows/Fonts/segoeuib.ttf",
        "C:/Windows/Fonts/arial.ttf" if not bold else "C:/Windows/Fonts/arialbd.ttf",
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    ]
    for path in candidates:
        if Path(path).is_file():
            try:
                return ImageFont.truetype(path, size)
            except Exception:
                pass
    return ImageFont.load_default()


def generate_cover_image(slug: str, title: str, target_role: str, tools: list[str], palette: tuple[str, str, str]) -> str:
    """Generate a crisp 1200x675 course preview WebP in static/images/courses/."""
    out_dir = Path(settings.BASE_DIR) / "static" / "images" / "courses"
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / f"{slug}.webp"

    w, h = 1200, 675
    bg_hex, accent_hex, chip_hex = palette
    img = Image.new("RGB", (w, h), bg_hex)
    draw = ImageDraw.Draw(img)

    # Subtle geometric grid / tech circuit accent
    for x in range(0, w, 60):
        draw.line([(x, 0), (x, h)], fill=(255, 255, 255, 18) if False else "#1e293b", width=1)
    for y in range(0, h, 60):
        draw.line([(0, y), (w, y)], fill="#1e293b", width=1)

    # Accent circles on right
    draw.ellipse([w - 420, -100, w + 120, 440], outline=accent_hex, width=3)
    draw.ellipse([w - 320, 40, w + 40, 400], outline=chip_hex, width=2)
    draw.rectangle([72, 72, 260, 108], fill=accent_hex)

    f_badge = _load_font(18, bold=True)
    f_title = _load_font(48, bold=True)
    f_sub = _load_font(26, bold=False)
    f_chip = _load_font(20, bold=True)

    draw.text((88, 79), "MENTIFY TECH", fill="#ffffff", font=f_badge)

    # Wrap title cleanly
    words = title.split()
    lines, cur = [], ""
    for word in words:
        test = (cur + " " + word).strip()
        if len(test) > 28 and cur:
            lines.append(cur)
            cur = word
        else:
            cur = test
    if cur:
        lines.append(cur)

    y_text = 165
    for line in lines[:3]:
        draw.text((72, y_text), line, fill="#f8fafc", font=f_title)
        y_text += 62

    draw.text((72, y_text + 16), f"Outcome: {target_role}", fill="#cbd5e1", font=f_sub)

    # Tool stack pills at bottom
    x_chip = 72
    y_chip = 530
    for tool in tools[:4]:
        tw = int(draw.textlength(tool, font=f_chip)) + 32
        if x_chip + tw > w - 60:
            break
        draw.rounded_rectangle([x_chip, y_chip, x_chip + tw, y_chip + 44], radius=10, fill=chip_hex, outline=accent_hex, width=2)
        draw.text((x_chip + 16, y_chip + 10), tool, fill="#f8fafc", font=f_chip)
        x_chip += tw + 14

    img.save(out_path, "WEBP", quality=88)
    return f"/static/images/courses/{slug}.webp"


NEW_PROGRAMMES = [
    {
        "title": "12-Week Practical Data Engineering Programme",
        "slug": "data-engineering-programme",
        "track": Course.Track.TECH,
        "subject_area": "Data Engineering",
        "target_role": "Junior Data Engineer",
        "duration_label": "12 Weeks",
        "delivery_mode": "Hybrid / Online",
        "price_kes": 12000,
        "palette": ("#0f172a", "#0f766e", "#134e4a"),
        "tools_stack": ["Python", "SQL", "Apache Airflow", "Apache Spark", "BigQuery", "Docker"],
        "description": (
            "An outcome-driven 12-week Data Engineering programme designed to take you from SQL & Python "
            "to building production batch and streaming pipelines. You will orchestrate workflows with Apache Airflow, "
            "process large datasets with Apache Spark, model analytical warehouses, and deploy cloud-ready data stacks."
        ),
        "curriculum_modules": [
            {
                "week": "Weeks 1–3",
                "title": "SQL Warehousing & Python ETL Foundations",
                "summary": "Master analytical SQL, dimensional modeling (star/snowflake schemas), and clean Python data ingestion scripts.",
                "topics": ["Advanced SQL (Window Functions, CTEs)", "Dimensional Modeling", "Python APIs & Parquet Ingestion", "Dockerized Postgres"],
                "milestone_project": "Automated Sales & M-Pesa Ledger ETL Pipeline into a Star-Schema Warehouse",
            },
            {
                "week": "Weeks 4–6",
                "title": "Workflow Orchestration with Apache Airflow",
                "summary": "Build fault-tolerant DAGs with retries, SLAs, data quality checks, and idempotent backfills.",
                "topics": ["Airflow Architecture & DAGs", "TaskFlow API & Sensors", "Data Quality Gates", "Containerized Scheduling"],
                "milestone_project": "Production Airflow DAG Orchestrating Daily Multi-Source Ingestion & Validation",
            },
            {
                "week": "Weeks 7–9",
                "title": "Distributed Processing with Apache Spark & Cloud",
                "summary": "Transform gigabyte-scale datasets with PySpark and load into cloud data warehouses.",
                "topics": ["PySpark DataFrames & Partitioning", "Cloud Object Storage (S3/R2/GCS)", "BigQuery / DuckDB Warehousing", "dbt Transformations"],
                "milestone_project": "PySpark Transformation Job Processing 5M+ Event Rows into Cloud Warehouse Tables",
            },
            {
                "week": "Weeks 10–12",
                "title": "Capstone: End-to-End Deployable Data Platform",
                "summary": "Combine ingestion, orchestration, Spark transforms, and BI dashboards into one deployed portfolio system.",
                "topics": ["CI/CD for Data Pipelines", "Cost & Query Optimization", "Monitoring & Alerting", "Technical Architecture Demo"],
                "milestone_project": "End-to-End Airflow + Spark + Cloud Warehouse + Metabase Dashboard (Deployable Capstone)",
            },
        ],
    },
    {
        "title": "AI & Machine Learning Engineering",
        "slug": "ai-ml-engineering",
        "track": Course.Track.TECH,
        "subject_area": "AI & ML Engineering",
        "target_role": "AI / ML Engineer",
        "duration_label": "12 Weeks",
        "delivery_mode": "Hybrid / Online",
        "price_kes": 12500,
        "palette": ("#0f172a", "#7c3aed", "#3b0764"),
        "tools_stack": ["PyTorch", "Scikit-learn", "FastAPI", "RAG / LLMs", "Docker", "MLflow"],
        "description": (
            "Go beyond notebooks to engineer, evaluate, and deploy real machine learning and LLM-powered applications. "
            "Learn classical ML, deep learning with PyTorch, Retrieval-Augmented Generation (RAG), and FastAPI model serving."
        ),
        "curriculum_modules": [
            {
                "week": "Weeks 1–3",
                "title": "Applied ML Pipelines & Feature Engineering",
                "summary": "Build reproducible Scikit-learn pipelines with proper validation, imbalance handling, and experiment tracking.",
                "topics": ["Cross-Validation & Leakage Prevention", "Feature Pipelines", "Tree Ensembles (XGBoost/LightGBM)", "MLflow Tracking"],
                "milestone_project": "Credit Risk Scoring Model with Full Experiment Tracking & SHAP Explainability",
            },
            {
                "week": "Weeks 4–6",
                "title": "Deep Learning & Computer Vision with PyTorch",
                "summary": "Train and fine-tune neural networks for image classification and tabular/sequence tasks.",
                "topics": ["PyTorch Tensors & Autograd", "Transfer Learning (CNNs/ViT)", "Training Loops & Mixed Precision", "Error Analysis"],
                "milestone_project": "Fine-Tuned Crop/Document Vision Classifier Packaged as an Inference Module",
            },
            {
                "week": "Weeks 7–9",
                "title": "LLM Engineering, Embeddings & RAG Systems",
                "summary": "Design production-grade Retrieval-Augmented Generation with chunking, vector search, and evals.",
                "topics": ["Chunking & Vector Indexing", "Hybrid Search & Reranking", "Prompt Guardrails & Structured Outputs", "RAG Evaluation"],
                "milestone_project": "Domain-Grounded RAG Assistant with Citation Verification & Eval Suite",
            },
            {
                "week": "Weeks 10–12",
                "title": "Model Serving, Docker & Capstone Deployment",
                "summary": "Ship your ML/LLM system behind a FastAPI service with monitoring and latency budgets.",
                "topics": ["FastAPI Async Inference", "Dockerizing ML Services", "Drift & Latency Monitoring", "Live Capstone Demo"],
                "milestone_project": "Deployed AI/ML API Service with Live Web UI, Monitoring & Load Benchmarks",
            },
        ],
    },
    {
        "title": "Cybersecurity & Defensive Operations",
        "slug": "cybersecurity-defensive-operations",
        "track": Course.Track.SPECIALIST,
        "subject_area": "Cybersecurity",
        "target_role": "Junior SOC Analyst / Security Engineer",
        "duration_label": "12 Weeks",
        "delivery_mode": "Hybrid / Online",
        "price_kes": 11500,
        "palette": ("#090d16", "#dc2626", "#450a0a"),
        "tools_stack": ["Linux", "Wireshark", "Nmap", "Wazuh SIEM", "OWASP ZAP", "Python"],
        "description": (
            "Hands-on defensive and offensive security training focused on real-world SOC workflows, network forensics, "
            "web application vulnerability testing, and SIEM incident response."
        ),
        "curriculum_modules": [
            {
                "week": "Weeks 1–3",
                "title": "Linux Hardening & Network Packet Analysis",
                "summary": "Understand TCP/IP internals, firewalling, SSH hardening, and packet capture inspection.",
                "topics": ["Linux Permissions & Systemd", "TCP/IP, DNS & TLS Inspection", "Wireshark Traffic Forensics", "UFW / iptables"],
                "milestone_project": "Network Traffic Forensics Report Identifying Simulated C2 & Exfiltration",
            },
            {
                "week": "Weeks 4–6",
                "title": "Web Application Security & OWASP Top 10",
                "summary": "Test and remediate SQLi, XSS, broken access control, and authentication flaws.",
                "topics": ["OWASP Top 10 Exploits", "Burp Suite / OWASP ZAP", "Auth & Session Security", "Secure Patch Verification"],
                "milestone_project": "Full Vulnerability Assessment & Remediation Report on a Vulnerable Web App",
            },
            {
                "week": "Weeks 7–9",
                "title": "SIEM Detection, Log Correlation & Incident Response",
                "summary": "Deploy Wazuh SIEM, write detection rules, and triage simulated attacks.",
                "topics": ["Wazuh Agent Deployment", "Sysmon & Auth Log Parsing", "Writing Sigma/Detection Rules", "IR Playbooks"],
                "milestone_project": "Live Home-Lab SIEM Detecting Brute-Force & Privilege Escalation Alerts",
            },
            {
                "week": "Weeks 10–12",
                "title": "Capstone: Purple-Team Defense & Hardening Audit",
                "summary": "Run a full attack-and-defend simulation and present an executive incident report.",
                "topics": ["Cloud & IAM Misconfigurations", "Automated Security Scanning", "Executive Reporting", "Capstone Defense"],
                "milestone_project": "End-to-End Hardened Linux + Web + SIEM Lab with Documented Incident Playbook",
            },
        ],
    },
    {
        "title": "Cloud & DevOps Engineering",
        "slug": "cloud-devops-engineering",
        "track": Course.Track.TECH,
        "subject_area": "Cloud Engineering",
        "target_role": "Junior Cloud / DevOps Engineer",
        "duration_label": "12 Weeks",
        "delivery_mode": "Hybrid / Online",
        "price_kes": 11500,
        "palette": ("#0f172a", "#0284c7", "#0c4a6e"),
        "tools_stack": ["AWS / GCP", "Docker", "Terraform", "GitHub Actions", "Nginx", "Linux"],
        "description": (
            "Learn to architect, automate, and operate reliable cloud infrastructure. Master Linux servers, Docker "
            "containers, Infrastructure-as-Code with Terraform, CI/CD pipelines, and observability."
        ),
        "curriculum_modules": [
            {
                "week": "Weeks 1–3",
                "title": "Linux Administration, Networking & Nginx",
                "summary": "Configure production Linux hosts, reverse proxies, TLS certificates, and DNS routing.",
                "topics": ["Shell Scripting & Processes", "VPCs, Subnets & Security Groups", "Nginx Reverse Proxy & SSL", "SSH Bastions"],
                "milestone_project": "Production-Hardened Multi-Service Linux Server with Automated TLS",
            },
            {
                "week": "Weeks 4–6",
                "title": "Containers & CI/CD Automation",
                "summary": "Package applications cleanly with multi-stage Dockerfiles and deploy via GitHub Actions.",
                "topics": ["Multi-Stage Dockerfiles", "Docker Compose Stacks", "GitHub Actions CI/CD", "Automated Rollbacks"],
                "milestone_project": "Zero-Downtime CI/CD Pipeline Building & Deploying a Containerized App",
            },
            {
                "week": "Weeks 7–9",
                "title": "Infrastructure as Code with Terraform",
                "summary": "Provision repeatable cloud compute, managed databases, and object storage using Terraform.",
                "topics": ["Terraform State & Modules", "IAM Least-Privilege Policies", "Managed Postgres & S3", "Secret Management"],
                "milestone_project": "Terraform-Provisioned Cloud Environment with Remote State & IAM Roles",
            },
            {
                "week": "Weeks 10–12",
                "title": "Observability, Scaling & Capstone",
                "summary": "Add centralized logs, metrics alerts, and load testing to a complete cloud deployment.",
                "topics": ["Prometheus & Grafana", "Structured Logging", "Autoscaling & Cost Guardrails", "Architecture Defense"],
                "milestone_project": "Multi-Tier Cloud Infrastructure Deployed via Terraform + CI/CD + Monitoring",
            },
        ],
    },
    {
        "title": "Internet of Things (IoT) Systems",
        "slug": "internet-of-things-iot-systems",
        "track": Course.Track.SPECIALIST,
        "subject_area": "IoT",
        "target_role": "IoT Solutions Engineer",
        "duration_label": "10 Weeks",
        "delivery_mode": "Hybrid / Lab + Online",
        "price_kes": 11000,
        "palette": ("#0f172a", "#059669", "#064e3b"),
        "tools_stack": ["ESP32", "MQTT", "MicroPython / C++", "InfluxDB", "Grafana", "REST APIs"],
        "description": (
            "Design connected hardware-to-cloud systems for agriculture, energy, and cold-chain monitoring. "
            "Wire sensors to ESP32 microcontrollers, stream telemetry over MQTT, and build live alert dashboards."
        ),
        "curriculum_modules": [
            {
                "week": "Weeks 1–3",
                "title": "Sensors, ESP32 & Edge Firmware",
                "summary": "Interface temperature, humidity, relay, and analog sensors safely with ESP32.",
                "topics": ["GPIO, ADC, I2C & SPI", "ESP32 Wi-Fi & Power Budgets", "Deep Sleep Optimization", "Sensor Calibration"],
                "milestone_project": "Low-Power ESP32 Environmental Sensor Node with Local Serial & OLED Readout",
            },
            {
                "week": "Weeks 4–6",
                "title": "MQTT Telemetry & Cloud Ingestion",
                "summary": "Stream reliable sensor payloads using MQTT brokers, TLS, and offline buffering.",
                "topics": ["MQTT Pub/Sub & QoS", "JSON Payload Schemas", "Broker Security & TLS", "Edge Reconnect Logic"],
                "milestone_project": "Multi-Node MQTT Telemetry Pipeline Streaming Live Readings to Cloud Broker",
            },
            {
                "week": "Weeks 7–10",
                "title": "Time-Series Dashboards, Alerts & Capstone",
                "summary": "Store telemetry in InfluxDB/Postgres, visualize in Grafana, and trigger SMS/WhatsApp alerts.",
                "topics": ["Time-Series Storage", "Grafana Dashboards & Thresholds", "Remote Actuator Control", "Field Deployment"],
                "milestone_project": "End-to-End Smart Cold-Chain / Greenhouse Monitor with Live Cloud Dashboard & Alerts",
            },
        ],
    },
    {
        "title": "Robotics & Autonomous Systems",
        "slug": "robotics-autonomous-systems",
        "track": Course.Track.SPECIALIST,
        "subject_area": "Robotics",
        "target_role": "Robotics Software & Integration Engineer",
        "duration_label": "12 Weeks",
        "delivery_mode": "Hybrid / Lab + Online",
        "price_kes": 13000,
        "palette": ("#111827", "#ea580c", "#7c2d12"),
        "tools_stack": ["ROS 2", "Python / C++", "Gazebo Sim", "OpenCV", "PID Control", "LiDAR / IMU"],
        "description": (
            "Master robot kinematics, sensor fusion, PID control, and ROS 2 navigation. Simulate autonomous mobile "
            "robots in Gazebo and bridge your code to real differential-drive hardware."
        ),
        "curriculum_modules": [
            {
                "week": "Weeks 1–3",
                "title": "Robot Kinematics & Motor Control",
                "summary": "Model differential-drive kinematics, encoder feedback, and closed-loop PID velocity control.",
                "topics": ["Coordinate Frames & Transforms", "Differential Drive Math", "Encoders & PWM Drivers", "PID Tuning"],
                "milestone_project": "Closed-Loop Differential-Drive Velocity Controller with Odometry Tracking",
            },
            {
                "week": "Weeks 4–6",
                "title": "ROS 2 Architecture & Gazebo Simulation",
                "summary": "Build modular ROS 2 nodes, topics, services, and URDF robot models in Gazebo.",
                "topics": ["ROS 2 Nodes, Topics & Actions", "URDF / Xacro Modeling", "Gazebo Physics Sim", "TF2 Trees"],
                "milestone_project": "Simulated Mobile Robot Navigating Obstacles via ROS 2 Nodes in Gazebo",
            },
            {
                "week": "Weeks 7–9",
                "title": "Perception, SLAM & Path Planning",
                "summary": "Fuse IMU + LiDAR/camera data for mapping and autonomous waypoint navigation.",
                "topics": ["OpenCV Line/Marker Tracking", "2D LiDAR SLAM", "Nav2 Costmaps & Planners", "Obstacle Avoidance"],
                "milestone_project": "Autonomous SLAM Mapping & Waypoint Navigation Stack",
            },
            {
                "week": "Weeks 10–12",
                "title": "Capstone: Autonomous Delivery / Inspection Bot",
                "summary": "Integrate perception, localization, and motion control into a complete autonomous mission.",
                "topics": ["System Integration & Watchdogs", "Hardware-in-the-Loop", "Telemetry Logging", "Live Demo"],
                "milestone_project": "Autonomous Waypoint & Obstacle-Avoiding Robot Mission (Sim + Hardware Demo)",
            },
        ],
    },
    {
        "title": "Embedded Systems Engineering",
        "slug": "embedded-systems-engineering",
        "track": Course.Track.SPECIALIST,
        "subject_area": "Embedded Systems",
        "target_role": "Embedded Firmware Engineer",
        "duration_label": "12 Weeks",
        "delivery_mode": "Hybrid / Lab + Online",
        "price_kes": 12000,
        "palette": ("#0f172a", "#d97706", "#78350f"),
        "tools_stack": ["Embedded C", "STM32 / ARM", "FreeRTOS", "UART / SPI / I2C", "Logic Analyzer", "KiCad"],
        "description": (
            "Write deterministic, bare-metal and RTOS firmware in C for ARM Cortex-M microcontrollers. "
            "Debug hardware protocols with logic analyzers and design reliable embedded products."
        ),
        "curriculum_modules": [
            {
                "week": "Weeks 1–3",
                "title": "Embedded C & Bare-Metal Registers",
                "summary": "Master bitwise operations, memory-mapped I/O, interrupts, and hardware timers.",
                "topics": ["Pointers, Volatile & Bitmasks", "Clock Trees & Timers", "Interrupt Service Routines", "Linker Scripts"],
                "milestone_project": "Bare-Metal Interrupt-Driven Timer & PWM Controller on ARM Cortex-M",
            },
            {
                "week": "Weeks 4–6",
                "title": "Serial Buses & Hardware Debugging",
                "summary": "Implement UART, SPI, and I2C drivers and verify timing waveforms with a logic analyzer.",
                "topics": ["UART Ring Buffers & DMA", "SPI Flash & Displays", "I2C Sensor Drivers", "Logic Analyzer Debugging"],
                "milestone_project": "Custom Non-Blocking I2C/SPI Sensor Driver Library Verified on Logic Analyzer",
            },
            {
                "week": "Weeks 7–9",
                "title": "Real-Time Operating Systems (FreeRTOS)",
                "summary": "Architect deterministic multi-task firmware using tasks, queues, mutexes, and watchdogs.",
                "topics": ["Tasks & Priorities", "Queues & Semaphores", "Deadlock Avoidance", "Watchdog & Brownout Recovery"],
                "milestone_project": "Multi-Task FreeRTOS Data Logger with Safe Queue Synchronization",
            },
            {
                "week": "Weeks 10–12",
                "title": "Schematic Review, Bootloaders & Capstone",
                "summary": "Read PCB schematics, implement OTA/UART bootloading, and ship a reliable firmware project.",
                "topics": ["Reading KiCad Schematics", "Bootloader Concepts", "Power & EMI Basics", "Firmware Verification"],
                "milestone_project": "Production-Ready FreeRTOS Embedded Controller with Fault Recovery & Diagnostics",
            },
        ],
    },
    {
        "title": "GIS & Spatial Data Analytics",
        "slug": "gis-spatial-data-analytics",
        "track": Course.Track.SPECIALIST,
        "subject_area": "GIS",
        "target_role": "GIS & Spatial Data Analyst",
        "duration_label": "10 Weeks",
        "delivery_mode": "Hybrid / Online",
        "price_kes": 10500,
        "palette": ("#0f172a", "#16a34a", "#14532d"),
        "tools_stack": ["QGIS", "PostGIS", "GeoPandas", "Leaflet / Mapbox", "Remote Sensing", "SQL"],
        "description": (
            "Analyze satellite imagery, spatial databases, and location intelligence for urban planning, "
            "climate, logistics, and real estate using QGIS, PostGIS, Python GeoPandas, and interactive web maps."
        ),
        "curriculum_modules": [
            {
                "week": "Weeks 1–3",
                "title": "QGIS Cartography & Coordinate Systems",
                "summary": "Work confidently with projections, shapefiles, GeoPackages, and thematic map layouts.",
                "topics": ["CRS & Projections (WGS84/UTM)", "Vector Geoprocessing", "Raster Terrain & DEMs", "Print Cartography"],
                "milestone_project": "County Infrastructure & Flood-Risk Thematic Atlas in QGIS",
            },
            {
                "week": "Weeks 4–6",
                "title": "Spatial SQL with PostGIS & Python GeoPandas",
                "summary": "Run fast spatial joins, buffer analyses, and catchment queries at scale.",
                "topics": ["PostGIS Spatial Indexes", "ST_Intersects & Buffers", "GeoPandas & Shapely", "Satellite NDVI Analysis"],
                "milestone_project": "PostGIS + GeoPandas Site-Suitability & Catchment Analysis Pipeline",
            },
            {
                "week": "Weeks 7–10",
                "title": "Interactive Web Mapping & Capstone",
                "summary": "Publish spatial datasets as interactive web dashboards for decision-makers.",
                "topics": ["GeoJSON & Vector Tiles", "Leaflet / Folium Web Maps", "Spatial KPI Dashboards", "Capstone Presentation"],
                "milestone_project": "Interactive Web GIS Portal with Spatial Filtering & Satellite Overlay",
            },
        ],
    },
    {
        "title": "CAD & Engineering Product Design",
        "slug": "cad-engineering-product-design",
        "track": Course.Track.SPECIALIST,
        "subject_area": "CAD",
        "target_role": "Junior Mechanical / CAD Design Engineer",
        "duration_label": "10 Weeks",
        "delivery_mode": "Hybrid / Online",
        "price_kes": 10500,
        "palette": ("#0f172a", "#2563eb", "#1e3a8a"),
        "tools_stack": ["Fusion 360", "Parametric Modeling", "Assemblies", "GD&T Drawings", "FEA Stress Sim"],
        "description": (
            "Learn industry-standard parametric 3D CAD, mechanical assemblies, tolerance stack-ups, manufacturing "
            "drawings (GD&T), and structural FEA simulation for real physical products."
        ),
        "curriculum_modules": [
            {
                "week": "Weeks 1–3",
                "title": "Parametric Sketching & Solid Modeling",
                "summary": "Build fully constrained, parametric parts that update cleanly when dimensions change.",
                "topics": ["Design Intent & Constraints", "Extrude, Revolve & Sweep", "Patterning & Shelling", "Sheet Metal Basics"],
                "milestone_project": "Fully Parametric Mechanical Bracket & Enclosure Part Library",
            },
            {
                "week": "Weeks 4–6",
                "title": "Multi-Part Assemblies & Motion Joints",
                "summary": "Assemble mechanisms with realistic joints, interference checks, and Bills of Materials (BOM).",
                "topics": ["Bottom-Up & Top-Down Assemblies", "Revolute & Slider Joints", "Collision Detection", "Exploded BOMs"],
                "milestone_project": "Working Multi-Part Mechanical Assembly with Exploded View & BOM",
            },
            {
                "week": "Weeks 7–10",
                "title": "Engineering Drawings, FEA & Capstone",
                "summary": "Generate workshop-ready 2D blueprints with tolerances and validate strength with FEA.",
                "topics": ["ISO/ASME 2D Drawings", "Fits, Tolerances & GD&T", "Static Stress FEA", "Design Review"],
                "milestone_project": "Complete Manufacturing Package: 3D Assembly + FEA Report + 2D Workshop Drawings",
            },
        ],
    },
    {
        "title": "Solar PV & Electrical Systems (Technical Trades)",
        "slug": "solar-pv-electrical-systems",
        "track": Course.Track.SPECIALIST,
        "subject_area": "Technical Trades",
        "target_role": "Solar PV & Electrical Systems Technician",
        "duration_label": "8 Weeks",
        "delivery_mode": "Hybrid / Lab + Online",
        "price_kes": 9500,
        "palette": ("#0f172a", "#ca8a04", "#713f12"),
        "tools_stack": ["Load Sizing", "MPPT & Inverters", "LiFePO4 Batteries", "AC/DC Protection", "Single-Line Diagrams"],
        "description": (
            "Practical engineering and sizing for off-grid and hybrid solar PV installations. Learn load audits, "
            "array & inverter sizing, battery bank design, surge/earthing protection, and commissioning."
        ),
        "curriculum_modules": [
            {
                "week": "Weeks 1–3",
                "title": "Electrical Fundamentals & Site Load Audits",
                "summary": "Calculate daily watt-hour demand, peak surge loads, and cable voltage drops accurately.",
                "topics": ["AC/DC Power & Energy Math", "Appliance Load Audits", "Cable Sizing & Voltage Drop", "Safety & Lockout"],
                "milestone_project": "Complete Commercial/Residential Energy Audit & Cable Sizing Schedule",
            },
            {
                "week": "Weeks 4–6",
                "title": "PV Array, MPPT, Inverter & Battery Sizing",
                "summary": "Design string configurations, MPPT charge controllers, hybrid inverters, and LiFePO4 banks.",
                "topics": ["Series/Parallel PV Strings", "MPPT Voltage Windows", "Hybrid Inverter Topologies", "Battery Depth-of-Discharge"],
                "milestone_project": "Full 5 kVA Hybrid Solar System Specification & Bill of Quantities (BOQ)",
            },
            {
                "week": "Weeks 7–8",
                "title": "Protection, Earthing, Commissioning & Capstone",
                "summary": "Draw compliant single-line diagrams, select DC/AC breakers & SPDs, and run commissioning tests.",
                "topics": ["DC Isolators, Fuses & SPDs", "Earthing & Lightning Protection", "Commissioning Checklist", "Client Handover"],
                "milestone_project": "Commissioning-Ready Single-Line Diagram, Protection Schedule & Client Proposal",
            },
        ],
    },
]


EXISTING_UPDATES = {
    "intro-to-programming-building-with-ai": {
        "target_role": "Junior Python & AI App Builder",
        "duration_label": "8 Weeks",
        "delivery_mode": "Hybrid / Online",
        "tools_stack": ["Python", "Git", "REST APIs", "AI Assistants", "Streamlit / Flask"],
        "curriculum_modules": [
            {
                "week": "Weeks 1–3",
                "title": "Python Foundations & Problem Solving",
                "summary": "Build confidence with variables, control flow, functions, data structures, and Git.",
                "topics": ["Python Syntax & Loops", "Lists, Dicts & Files", "Debugging & Git", "Clean Functions"],
                "milestone_project": "CLI Budget & Study Tracker Saved to JSON/CSV",
            },
            {
                "week": "Weeks 4–6",
                "title": "Working with APIs & AI Tools",
                "summary": "Connect Python apps to live web APIs and AI endpoints to automate real workflows.",
                "topics": ["HTTP & JSON APIs", "Prompting & Structured Outputs", "Error Handling", "Testing"],
                "milestone_project": "AI-Powered Document Summarizer & Quiz Generator Script",
            },
            {
                "week": "Weeks 7–8",
                "title": "Web Interface & Capstone Deployment",
                "summary": "Wrap your Python + AI workflow into a shareable web app.",
                "topics": ["Web Forms & Routes", "Environment Secrets", "Cloud Deployment", "Live Demo"],
                "milestone_project": "Deployed AI Utility Web App with Live URL",
            },
        ],
    },
    "foundations-of-data-stats-ml": {
        "target_role": "Junior Data & ML Analyst",
        "duration_label": "10 Weeks",
        "delivery_mode": "Hybrid / Online",
        "tools_stack": ["Python", "Pandas", "Statistics", "SQL", "Scikit-learn"],
        "curriculum_modules": [
            {
                "week": "Weeks 1–3",
                "title": "Data Wrangling with Pandas & SQL",
                "summary": "Clean messy datasets, aggregate metrics, and answer business questions with SQL and Pandas.",
                "topics": ["Data Cleaning & Joins", "GroupBy & Pivots", "SQL Aggregations", "Exploratory Charts"],
                "milestone_project": "Exploratory Business & Operations Analytics Report",
            },
            {
                "week": "Weeks 4–7",
                "title": "Applied Probability, Hypothesis Testing & Regression",
                "summary": "Use statistics and regression models to make defensible, data-backed decisions.",
                "topics": ["Distributions & Confidence Intervals", "A/B Hypothesis Testing", "Linear & Logistic Regression", "Model Diagnostics"],
                "milestone_project": "Statistical A/B Test & Churn Driver Analysis",
            },
            {
                "week": "Weeks 8–10",
                "title": "Supervised ML & Capstone",
                "summary": "Train, evaluate, and present an end-to-end predictive analytics model.",
                "topics": ["Train/Test Splits & Metrics", "Decision Trees & Ensembles", "Feature Importance", "Executive Presentation"],
                "milestone_project": "End-to-End Predictive Analytics Case Study & Model Report",
            },
        ],
    },
    "software-engineering-fundamentals": {
        "target_role": "Junior Backend / Full-Stack Developer",
        "duration_label": "10 Weeks",
        "delivery_mode": "Hybrid / Online",
        "tools_stack": ["Python / Django", "PostgreSQL", "Git", "REST APIs", "Docker"],
        "curriculum_modules": [
            {
                "week": "Weeks 1–3",
                "title": "Clean Architecture, Git & Relational Databases",
                "summary": "Design normalized relational schemas and collaborate with clean Git workflows.",
                "topics": ["OOP & Modular Code", "PostgreSQL & Indexing", "Git Branching & PRs", "Unit Testing"],
                "milestone_project": "Normalized Multi-Table Database & CLI/Service Layer with Unit Tests",
            },
            {
                "week": "Weeks 4–7",
                "title": "Backend Web & REST API Engineering",
                "summary": "Build secure, authenticated web applications and RESTful APIs.",
                "topics": ["Auth & Permissions", "REST API Design", "Validation & Error Handling", "Background Tasks"],
                "milestone_project": "Authenticated REST API & Web App with Role-Based Access",
            },
            {
                "week": "Weeks 8–10",
                "title": "Containerization, Testing & Capstone Deployment",
                "summary": "Dockerize, test, and ship a production-ready web service.",
                "topics": ["Docker & Env Config", "Integration Tests", "Logging & Health Checks", "Live Deployment"],
                "milestone_project": "Production-Deployed Full-Stack Web Application",
            },
        ],
    },
    "applied-ml-intro-to-mlops": {
        "target_role": "MLOps & Applied ML Engineer",
        "duration_label": "10 Weeks",
        "delivery_mode": "Hybrid / Online",
        "tools_stack": ["Scikit-learn", "PyTorch", "MLflow", "FastAPI", "Docker"],
        "curriculum_modules": [
            {
                "week": "Weeks 1–3",
                "title": "Reproducible Training & Experiment Tracking",
                "summary": "Turn ad-hoc notebooks into versioned training pipelines tracked in MLflow.",
                "topics": ["Pipeline Refactoring", "MLflow Metrics & Artifacts", "Dataset Versioning", "Hyperparameter Tuning"],
                "milestone_project": "Reproducible ML Training Pipeline with MLflow Registry",
            },
            {
                "week": "Weeks 4–7",
                "title": "Containerized Model Serving & CI/CD",
                "summary": "Serve models reliably over FastAPI and automate validation in CI.",
                "topics": ["FastAPI Inference Endpoints", "Pydantic Schemas", "Docker Images", "Automated Model Tests"],
                "milestone_project": "Dockerized FastAPI Model Service with Automated CI Smoke Tests",
            },
            {
                "week": "Weeks 8–10",
                "title": "Monitoring, Drift Detection & Capstone",
                "summary": "Monitor live predictions for data drift and latency regressions.",
                "topics": ["Data & Concept Drift", "Shadow Deployments", "Rollback Strategies", "Capstone Demo"],
                "milestone_project": "End-to-End Deployed ML System with Live Drift Monitoring Dashboard",
            },
        ],
    },
}


class Command(BaseCommand):
    help = "Generate course preview images and seed outcome-driven tech & specialist programmes."

    def handle(self, *args, **options):
        User = get_user_model()
        default_tutor = (
            User.objects.filter(role__in=["tutor", "admin"], is_active=True)
            .order_by("id")
            .first()
        )

        # 1. Enrich existing courses without overwriting their title/description/cohorts
        for slug, extra in EXISTING_UPDATES.items():
            course = Course.objects.filter(slug=slug).first()
            if not course:
                continue
            changed = []
            for field in ("target_role", "duration_label", "delivery_mode", "tools_stack", "curriculum_modules"):
                if not getattr(course, field):
                    setattr(course, field, extra[field])
                    changed.append(field)
            if not course.cover_image_url:
                palette = ("#0f172a", "#0f766e", "#134e4a")
                course.cover_image_url = generate_cover_image(
                    course.slug, course.title, extra["target_role"], extra["tools_stack"], palette
                )
                changed.append("cover_image_url")
            if changed:
                course.save(update_fields=changed)
                self.stdout.write(self.style.SUCCESS(f"Enriched existing course: {course.title} ({', '.join(changed)})"))

        # 2. Seed new programmes (excluding 3D printing)
        start = date.today() + timedelta(days=14)
        end = start + timedelta(weeks=12)

        for spec in NEW_PROGRAMMES:
            cover_url = generate_cover_image(
                spec["slug"], spec["title"], spec["target_role"], spec["tools_stack"], spec["palette"]
            )
            course, created = Course.objects.get_or_create(
                slug=spec["slug"],
                defaults={
                    "title": spec["title"],
                    "description": spec["description"],
                    "track": spec["track"],
                    "subject_area": spec["subject_area"],
                    "level": Course.Level.OPEN,
                    "cover_image_url": cover_url,
                    "target_role": spec["target_role"],
                    "duration_label": spec["duration_label"],
                    "delivery_mode": spec["delivery_mode"],
                    "tools_stack": spec["tools_stack"],
                    "curriculum_modules": spec["curriculum_modules"],
                    "created_by": default_tutor,
                    "is_active": True,
                },
            )
            if not created:
                course.cover_image_url = course.cover_image_url or cover_url
                course.target_role = course.target_role or spec["target_role"]
                course.duration_label = course.duration_label or spec["duration_label"]
                course.delivery_mode = course.delivery_mode or spec["delivery_mode"]
                course.tools_stack = course.tools_stack or spec["tools_stack"]
                course.curriculum_modules = course.curriculum_modules or spec["curriculum_modules"]
                course.save()

            # Ensure at least one active cohort exists so visitors can inspect schedule / apply / enroll
            if not course.cohorts.filter(status=Cohort.Status.ACTIVE).exists():
                Cohort.objects.create(
                    course=course,
                    tutor=default_tutor,
                    name=f"Cohort 1 — {start.strftime('%b %Y')} Intake",
                    description=f"{spec['duration_label']} {spec['delivery_mode']} cohort focused on {spec['target_role']} outcomes.",
                    start_date=start,
                    end_date=end,
                    schedule_description="Saturdays 10:00 AM–1:00 PM EAT & Weekday Lab Support",
                    capacity=25,
                    price_kes=spec["price_kes"],
                    status=Cohort.Status.ACTIVE,
                )

            verb = "Created" if created else "Updated"
            self.stdout.write(self.style.SUCCESS(f"{verb}: {course.title}"))

        self.stdout.write(self.style.SUCCESS(f"Done. Total active courses: {Course.objects.filter(is_active=True).count()}"))
