class WorkspaceBuilder:
    MODULE_MAPPING = {
        "summary": "summary",
        "literature_review": "literature",
        "research_gap": "gap",
        "mentor_guidance": "mentor",
        "research_roadmap": "roadmap",
        "research_debate": "debate",
        "citation_trust_score": "citation",
        "research_evolution": "evolution",
    }

    @staticmethod
    def build_outputs(outputs):
        workspace = {
            "summary": None,
            "literature": None,
            "gap": None,
            "mentor": None,
            "roadmap": None,
            "debate": None,
            "citation": None,
            "evolution": None,
            "compare": None
        }
        for output in outputs:
            key = WorkspaceBuilder.MODULE_MAPPING.get(output.module)
            if not key:
                continue
            workspace[key] = {
                "id": output.id,
                "title": output.title,
                "content": output.content,
                "version": output.version,
                "status": output.status,
                "created_at": output.created_at
            }
        return workspace