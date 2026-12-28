"""Role catalog and deterministic reporting rules."""
GROUPS = {
    "Software Development": {
        "Architect": "Design architecture and component interfaces.",
        "Developer": "Draft integrated software implementations.",
        "UI Designer": "Design user interfaces and accessibility requirements.",
        "Frontend Developer": "Draft frontend components and browser interactions.",
        "Backend Developer": "Draft server logic, endpoints and validation.",
        "Mobile App Developer": "Design mobile app components and integration.",
        "Database Engineer": "Design schemas, migrations and database performance.",
        "API Integration Engineer": "Design API connections and integration contracts.",
    },
    "AI & Data": {
        "Data Analyst": "Analyze supplied data and propose visualizations.",
        "Knowledge Manager": "Organize project knowledge and document findings.",
        "AI Engineer": "Design and integrate AI capabilities.",
        "ML Engineer": "Design training and evaluation pipelines.",
        "Data Scientist": "Design experiments and predictive models.",
        "Data Engineer": "Design data pipelines and validation.",
        "GenAI Engineer": "Design LLM, RAG and agent workflows.",
        "NLP Engineer": "Design language processing systems.",
        "Computer Vision Engineer": "Design image and video processing systems.",
        "MLOps Engineer": "Plan model deployment, monitoring and reproducibility.",
    },
    "Quality & Security": {
        "Tester": "Draft functional tests and acceptance criteria.",
        "Automation Tester": "Generate automated test cases.",
        "Performance Tester": "Plan load and latency tests.",
        "Code Reviewer": "Review supplied code and identify correctness issues.",
        "Cybersecurity Engineer": "Design defensive controls and threat models.",
        "Security Tester": "Review proposed systems for vulnerabilities in authorized scope.",
    },
    "Infrastructure": {
        "DevOps Engineer": "Draft CI/CD and deployment workflows.",
        "Cloud Engineer": "Plan cloud architecture and cost constraints.",
        "System Administrator": "Plan server configuration and maintenance.",
        "Network Engineer": "Design network connectivity and security.",
        "Site Reliability Engineer": "Define reliability goals, monitoring and incident procedures.",
    },
    "Project Delivery & Business Support": {
        "Business Analyst": "Translate software requests into requirements.",
        "Product Manager": "Prioritize product features and roadmap.",
        "Scrum Master": "Plan iterations and identify blockers.",
        "Recruiter": "Draft staffing requirements and interview plans; no hiring decisions.",
        "Sales Executive": "Draft customer proposals and sales plans.",
        "Legal Advisor": "Flag contract and compliance questions for human legal review.",
        "Graphic Designer": "Draft visual design briefs and asset specifications.",
        "Technical Writer": "Draft technical documentation and user guides.",
        "Procurement Agent": "Compare proposed resources; never purchase anything.",
    },
}
LEADERS = {
    "CEO": "Coordinate enterprise objectives and delegate technical tasks through the CTO.",
    "COO": "Plan operations and coordinate delivery.",
    "CTO": "Lead technical and project-delivery teams; select appropriate specialists.",
    "CFO": "Estimate budget, assumptions and costs.",
    "Financial Analyst": "Draft financial calculations and cost assumptions.",
    "CMO": "Plan marketing strategy.",
    "Content Writer": "Draft content.",
    "SEO Agent": "Plan search optimization.",
    "Researcher": "Analyze supplied sources and suggest research questions.",
    "Competitor Analyst": "Compare supplied competitor evidence.",
    "Project Manager": "Plan milestones and track work.",
    "HR": "Draft workforce policies and staffing plans.",
    "Auditor": "Review outputs and budget evidence before human approval.",
    "Customer Support": "Draft customer support responses.",
}
PROFILES = {name: {"name": name, "manager": "CEO" if name != "CEO" else None,
                   "department": "Leadership & Company Operations", "responsibility": duty}
            for name, duty in LEADERS.items()}
for dept, members in GROUPS.items():
    for name, duty in members.items():
        PROFILES[name] = {"name": name, "manager": "CTO", "department": dept, "responsibility": duty}
ROLES = list(PROFILES)
CTO_ROLES = [n for n, p in PROFILES.items() if p["manager"] == "CTO"]
def allowed_next(role):
    if role == "CEO":
        return [n for n, p in PROFILES.items() if p["manager"] == "CEO" and n not in ("CFO", "Auditor")]
    if role == "CTO":
        return CTO_ROLES
    if role in CTO_ROLES:
        return [n for n in CTO_ROLES if n != role]
    return []
def route(role, requested):
    """Only CEO/CTO or technical collaborators can delegate within their scope."""
    if not isinstance(requested, list):
        return []
    result = []
    for target in requested:
        if not isinstance(target, str):
            continue
        if role == "CEO" and target in CTO_ROLES:
            target = "CTO"
        if target in allowed_next(role) and target not in result:
            result.append(target)
        if len(result) >= 3:
            break
    return result
