# Content: the seed domains

`build.py` reads the one JSON block below. Change the regions and domains to fit your group, then run `python3 build.py`. Region ids must match the `region in (...)` list in `supabase/schema.sql`; the build stops if they differ.

Domain ids are short lowercase words. The example list is a set of applied-GenAI and venture fields.

```json
{
  "regions": [
    {"id": "visual", "name": "Visual & Media GenAI", "hue": 180},
    {"id": "llm", "name": "LLMs & Agents", "hue": 212},
    {"id": "software", "name": "Building Software", "hue": 244},
    {"id": "venture", "name": "Product & Venture", "hue": 276},
    {"id": "fields", "name": "Fields", "hue": 308}
  ],
  "domains": [
    {"id": "imagegen", "name": "Image generation & diffusion", "region": "visual", "src": "S1"},
    {"id": "comfyui", "name": "ComfyUI workflows", "region": "visual", "src": "S1"},
    {"id": "lora", "name": "ControlNet & LoRA fine-tuning", "region": "visual", "src": "S1"},
    {"id": "magnific", "name": "Magnific & marketing visuals", "region": "visual", "src": "S1"},
    {"id": "videogen", "name": "Video generation", "region": "visual", "src": "S1"},
    {"id": "avatar", "name": "Audio, voice & avatars", "region": "visual", "src": "S1"},

    {"id": "prompting", "name": "Prompting & LLM apps", "region": "llm", "src": "S4"},
    {"id": "mcp", "name": "Agent skills & MCP", "region": "llm", "src": "S3"},
    {"id": "evals", "name": "Evals & LLM-as-judge", "region": "llm", "src": "S3"},
    {"id": "rag", "name": "RAG & knowledge systems", "region": "llm", "src": "S4"},
    {"id": "automation", "name": "Automation & no-code", "region": "llm", "src": "S4"},

    {"id": "web", "name": "Web fundamentals", "region": "software", "src": "S2"},
    {"id": "git", "name": "Git & GitHub", "region": "software", "src": "S2"},
    {"id": "ddd", "name": "Domain-driven design", "region": "software", "src": "S2"},
    {"id": "frontend", "name": "Frontend", "region": "software", "src": "S4"},
    {"id": "backend", "name": "Backend & APIs", "region": "software", "src": "S4"},
    {"id": "data", "name": "Data & analytics", "region": "software", "src": "S4"},

    {"id": "mvp", "name": "Discovery to MVP", "region": "venture", "src": "S2"},
    {"id": "growth", "name": "Marketing & growth", "region": "venture", "src": "S4"},
    {"id": "sales", "name": "Sales & partnerships", "region": "venture", "src": "S4"},
    {"id": "founding", "name": "Founding & fundraising", "region": "venture", "src": "S4"},
    {"id": "finance", "name": "Finance", "region": "venture", "src": "S4"},

    {"id": "design", "name": "Design & architecture", "region": "fields", "src": "S4"},
    {"id": "health", "name": "Healthcare", "region": "fields", "src": "S4"},
    {"id": "education", "name": "Education", "region": "fields", "src": "S4"},
    {"id": "law", "name": "Law & policy", "region": "fields", "src": "S4"},
    {"id": "hardware", "name": "Hardware & robotics", "region": "fields", "src": "S4"}
  ]
}
```
