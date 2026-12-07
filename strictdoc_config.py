from strictdoc.core.project_config import ProjectConfig

def create_config() -> ProjectConfig:
    return ProjectConfig(
        project_title="Regenerative Braking System",
        project_features=["HTML2PDF"],
        include_doc_paths=["docs/**"],
        exclude_doc_paths=["README.md"],
    )