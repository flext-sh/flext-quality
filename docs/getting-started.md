# FLEXT Quality Quick Start Guide

<!-- Revision 2026-12-09.1; Marlon Costa <marlon.costa@datacosmos.com.br>; Datacosmos. Scope: Pyrefly operational references. -->

<!-- TOC START -->

- [Table of Contents](#table-of-contents)
- [Current Status Notice](#current-status-notice)
  - [Implementation Status:](#implementation-status)
- [Prerequisites](#prerequisites)
- [Current Setup (Development/Transformation)](#current-setup-developmenttransformation)
  - [Step 1: Clone and Install](#step-1-clone-and-install)
  - [Step 2: Verify Current State](#step-2-verify-current-state)
  - [Step 3: Review Architecture](#step-3-review-architecture)
- [Intended Usage (Post-Transformation)](#intended-usage-post-transformation)
  - [Basic Quality Analysis (WORKING)](#basic-quality-analysis-working)
  - [CLI Usage (PLANNED - Pure FLEXT-CLI)](#cli-usage-planned-pure-flext-cli)
  - [Enterprise Dashboard (PLANNED - FLEXT-WEB)](#enterprise-dashboard-planned-flext-web)
  - [Integration with FLEXT Ecosystem (PLANNED)](#integration-with-flext-ecosystem-planned)
- [Enterprise Features (Post-Transformation)](#enterprise-features-post-transformation)
  - [Workspace Integration (Research-Based 2025 Patterns)](#workspace-integration-research-based-2025-patterns)
  - [Modern Tool Stack (Research-Based)](#modern-tool-stack-research-based)
  - [Configuration Management (Modern Standards)](#configuration-management-modern-standards)
- [Development Status & Roadmap](#development-status-roadmap)
  - [Phase 1: Critical Integration Fixes (Immediate)](#phase-1-critical-integration-fixes-immediate)
  - [Phase 2: Workspace Absorption (Week 2)](#phase-2-workspace-absorption-week-2)
  - [Phase 3: FLEXT Ecosystem Integration (Week 3)](#phase-3-flext-ecosystem-integration-week-3)
  - [Phase 4: Enterprise Features (Week 4)](#phase-4-enterprise-features-week-4)
- [Getting Involved in Transformation](#getting-involved-in-transformation)
  - [For Developers](#for-developers)
  - [For FLEXT Users](#for-flext-users)
  - [For Enterprise Teams](#for-enterprise-teams)
- [Support During Transformation](#support-during-transformation)
- [Related Documentation](#related-documentation)

<!-- TOC END -->

## Table of Contents

- [FLEXT Quality Quick Start Guide](#flext-quality-quick-start-guide)
  - [Table of Contents](#table-of-contents)
  - [Current Status Notice](#current-status-notice)
    - [**Implementation Status:**](#implementation-status)
  - [Prerequisites](#prerequisites)
  - [Current Setup (Development/Transformation)](#current-setup-developmenttransformation)
    - [**Step 1: Clone and Install**](#step-1-clone-and-install)
    - [**Step 2: Verify Current State**](#step-2-verify-current-state)
    - [**Step 3: Review Architecture**](#step-3-review-architecture)
  - [Intended Usage (Post-Transformation)](#intended-usage-post-transformation)
    - [**Basic Quality Analysis** (WORKING)](#basic-quality-analysis-working)
    - [**CLI Usage** (PLANNED - Pure FLEXT-CLI)](#cli-usage-planned-pure-flext-cli)
    - [**Enterprise Dashboard** (PLANNED - FLEXT-WEB)](#enterprise-dashboard-planned-flext-web)
    - [**Integration with FLEXT Ecosystem** (PLANNED)](#integration-with-flext-ecosystem-planned)
  - [Enterprise Features (Post-Transformation)](#enterprise-features-post-transformation)
    - [**Workspace Integration** (Research-Based 2025 Patterns)](#workspace-integration-research-based-2025-patterns)
    - [**Modern Tool Stack** (Research-Based)](#modern-tool-stack-research-based)
    - [**Configuration Management** (Modern Standards)](#configuration-management-modern-standards)
  - [Development Status & Roadmap](#development-status-roadmap)
    - [**Phase 1: Critical Integration Fixes (Immediate)**](#phase-1-critical-integration-fixes-immediate)
    - [**Phase 2: Workspace Absorption (Week 2)**](#phase-2-workspace-absorption-week-2)
    - [**Phase 3: FLEXT Ecosystem Integration (Week 3)**](#phase-3-flext-ecosystem-integration-week-3)
    - [**Phase 4: Enterprise Features (Week 4)**](#phase-4-enterprise-features-week-4)
  - [Getting Involved in Transformation](#getting-involved-in-transformation)
    - [**For Developers**](#for-developers)
    - [**For FLEXT Users**](#for-flext-users)
    - [**For Enterprise Teams**](#for-enterprise-teams)
  - [Support During Transformation](#support-during-transformation)

**Version**: 0.12.0-dev | **Status**: Accessibility Improvements Needed · 1.0.0 Current
| **Updated**: 2026-04-14

Type-checking update (2026-12-09): current validation uses workspace-root `make check`
and Pyrefly with the generated `[tool.pyrefly]` configuration. The dated transformation
status, proposed APIs, roadmap and estimates below remain historical context; they do
not establish current gate results.

---

## Current Status Notice

**FLEXT Quality** has solid domain architecture with critical accessibility barriers
requiring resolution.

### **Implementation Status:**

- ✅ **Domain Architecture** - Complete entity design with r patterns
- ✅ **Service Layer** - Functional services with proper error handling
- ❌ **Core Analyzer** - FlextQualityCodeAnalyzer implemented but blocked by model
  import issues
- ❌ **Quality Gates** - Import failures prevent type checking and test execution
- ⚠️ **FLEXT Integration** - Partial flext-core usage with BaseModel compatibility
  issues
- ⚠️ **Documentation** - Status indicators need synchronization across files

**For developers**: See TODO.md for accurate technical assessment and priorities.

---

## Prerequisites

- **Python 3.13+** with type annotation support
- **FLEXT ecosystem** dependencies (flext-core, flext-cli, etc.)
- **Modern quality tools**: Ruff, Pyrefly, Bandit (managed via project)
- **Poetry** for dependency management

## Current Setup (Development/Transformation)

### **Step 1: Clone and Install**

```bash

# Clone the repository
git clone <repository-url>
cd flext-quality

# Install dependencies
make setup

# Activate environment
make setup
```

### **Step 2: Verify Current State**

Use `make check` for current type validation. The other diagnostic commands and expected
import failures in this block are historical references from the 2026-04-14 snapshot,
not current execution instructions. Run current validation from the active workspace
root through the documented Make lifecycle.

```bash
# Check import status (currently blocked by model compatibility)
python -c "from flext_quality import CodeAnalyzer" # AttributeError expected

# Current native validation, including the configured Pyrefly gate
make check

# Test execution blocked by import issues
pytest tests/ -v # AttributeError expected

# Direct analyzer import works (bypasses model issues)
python -c "from flext_quality import FlextQualityCodeAnalyzer; u.Cli.print('Direct \
    import successful')"
```

### **Step 3: Review Architecture**

```bash
# Explore the excellent domain architecture
ls -la src/flext_quality/

# entities.py     - Core business entities ✅

# value_objects.py - Quality metrics and scores ✅

# services.py     - Domain services (needs consolidation)

# api.py          - API facade (90% not implemented)

# cli.py          - CLI interface (needs flext-cli conversion)
```

---

## Intended Usage (Post-Transformation)

### **Basic Quality Analysis** (WORKING)

```python
from __future__ import annotations

from collections.abc import (
    Iterable,
    Iterator,
    Mapping,
    MutableMapping,
    MutableSequence,
    Sequence,
)

from flext_quality import FlextQualityCodeAnalyzer, FlextQualityService


# Option 1: Service Layer Approach
def service_analysis() -> None:
    service = FlextQualityService()

    # Create project with quality thresholds
    project_result = service.create_project(
        name="my_project",
        project_path="./src",
        _min_coverage=85.0,  # Note: internal parameter name
        _max_complexity=10,
    )

    if project_result.success:
        project = project_result.value
        print(f"✅ Project: {project.name}")
        print(f"📁 Path: {project.project_path}")
        print(f"🎯 Min Coverage: {project.min_coverage}")


# Option 2: Direct Analysis Engine
def direct_analysis() -> None:
    # Analyze project directly
    analyzer = FlextQualityCodeAnalyzer("./src")

    # Run comprehensive analysis
    analysis_result = analyzer.analyze_project(
        include_security=True,
        include_complexity=True,
        include_dead_code=True,
        include_duplicates=True,
    )

    # Get results
    score = analyzer.get_quality_score()
    grade = analyzer.get_quality_grade()

    print(f"📊 Quality Score: {score}")
    print(f"🏆 Quality Grade: {grade}")
    print(f"📄 Files Analyzed: {analysis_result.overall_metrics.files_analyzed}")
    print(f"📏 Total Lines: {analysis_result.overall_metrics.total_lines}")


# Run both approaches
service_analysis()
direct_analysis()
```

### **CLI Usage** (PLANNED - Pure FLEXT-CLI)

```bash
# Comprehensive project analysis
flext-quality analyze --projects ./src --format html --output quality-report.html

# Quality gate validation with thresholds
flext-quality validate --thresholds quality-settings.toml

# Workspace-wide quality analysis (absorbing workspace scripts)
flext-quality workspace-analyze --parallel --security-scan

# Quality metrics collection
flext-quality metrics --projects ./src --export json

# Code fixing automation (absorbing gradual_lint_fixer.py)
flext-quality fix --projects ./src --auto-approve --backup
```

### **Enterprise Dashboard** (PLANNED - FLEXT-WEB)

```python
from flext_quality import FlextQualityWeb

# Create enterprise quality dashboard
quality_web = FlextQualityWeb()
dashboard = quality_web.create_enterprise_dashboard()

# Dashboard features (planned):

# - Real-time quality metrics overview

# - Project health trends and analytics

# - Issue management and resolution tracking

# - Executive reporting with quality KPIs

# - Team collaboration and code review integration
```

### **Integration with FLEXT Ecosystem** (PLANNED)

```text
# FLEXT-API integration for programmatic access
from flext_api import FlextApiRouter
from flext_quality import FlextQualityApiRouter

api_router = FlextApiRouter()
api_router.include_router(FlextQualityApiRouter())

# FLEXT-AUTH integration for enterprise security
from flext_auth import FlextAuthMiddleware
from flext_quality import FlextQualityAuthenticatedService

quality_service = FlextQualityAuthenticatedService(
    auth_middleware=FlextAuthMiddleware()
)
```

---

## Enterprise Features (Post-Transformation)

The following workspace, tool-stack and configuration proposals preserve the original
2025/2026 design. Their MyPy/PyRight names, plugin features and planned TOML keys are
historical; they do not configure the current Pyrefly checker. Its configuration is
projected from the Infra owner into `[tool.pyrefly]` and validated through `make check`.

### **Workspace Integration** (Research-Based 2025 Patterns)

FLEXT Quality will absorb and modernize all workspace quality functionality:

```python
# Absorbing workspace scripts into unified architecture:
WORKSPACE_INTEGRATION = {
    "quality_gateway.py": "FlextQualityGateway - Enterprise quality gates",
    "complete_quality_analysis.py": "FlextQualityAnalyzer - Multi-tool analysis",
    "gradual_lint_fixer.py": "FlextQualityFixer - Automated code remediation",
    "mypy_analyzer.py": "Type analysis integration with dual MyPy/PyRight",
    "pattern_audit_system.py": "FlextQualityValidator - Pattern detection",
    "flext_tools/quality_*": "Core quality bridge and gateway integration",
}
```

### **Modern Tool Stack** (Research-Based)

```python
# 2025 Enterprise Quality Stack Integration
ENTERPRISE_TOOLS = {
    "ruff": {
        "description": "Rust-based linting, 3453+ patterns, extremely fast",
        "features": "TOML settings, hierarchical overrides, pre-commit integration",
    },
    "mypy": {
        "description": "Industry standard type checking with plugin system",
        "features": "Strict mode, incremental cache, enterprise reporting",
    },
    "bandit": {
        "description": "Security vulnerability scanning",
        "features": "CVE detection, custom rules, CI/CD integration",
    },
    "coverage.py": {
        "description": "Test coverage measurement and reporting",
        "features": "Branch coverage, HTML/XML reports, threshold enforcement",
    },
}
```

### **Configuration Management** (Modern Standards)

```toml
# quality-settings.toml (PLANNED)
[tool.flext_quality]
project_name = "my-enterprise-project"
python_version = "3.13"

[tool.flext_quality.analysis]
min_coverage = 90.0
max_complexity = 10
security_level = "enterprise"
enable_parallel = true

[tool.flext_quality.tools.ruff]
extend = "enterprise-python.toml"
line_length = 88
target_version = "py313"

[tool.flext_quality.tools.mypy]
strict = true
disallow_untyped_defs = true
warn_return_any = true

[tool.flext_quality.reporting]
formats = ["html", "json", "pdf"]
include_executive_summary = true
include_trend_analysis = true
```

---

## Development Status & Roadmap

### **Phase 1: Critical Integration Fixes (Immediate)**

- 🔥 Fix FlextModels.BaseModel compatibility issues in models.py
- 🔥 Resolve import failures to enable module loading
- 🔥 Restore standard import accessibility for core components
- 🔥 Enable type checking and test execution once imports work

### **Phase 2: Workspace Absorption (Week 2)**

- 📦 Absorb all `scripts/quality/*.py` functionality
- 📦 Integrate `flext_tools` quality components
- 🔧 Implement modern Python quality stack (Ruff, MyPy, etc.)

### **Phase 3: FLEXT Ecosystem Integration (Week 3)**

- 🖥️ Convert to pure FLEXT-CLI (remove argparse)
- 🌐 Implement FLEXT-WEB enterprise dashboard
- 🗄️ Add proper repository layer with database persistence
- 🔐 Integrate FLEXT-AUTH for enterprise security

### **Phase 4: Enterprise Features (Week 4)**

- 📊 Executive reporting and quality KPIs
- 🤝 Team collaboration and code review integration
- 📈 Quality trend analysis and predictive insights
- 🔄 CI/CD pipeline integration with quality gates

---

## Getting Involved in Transformation

### **For Developers**

1. Review TODO.md for detailed transformation plan
1. Focus on Phase 1 critical fixes first
1. Follow FLEXT standards (unified classes, r patterns, etc.)
1. Contribute to fixing type errors and API implementations

### **For FLEXT Users**

1. Wait for transformation completion (2-3 weeks)
1. Prepare projects for integration with new quality platform
1. Review planned CLI and API interfaces
1. Provide feedback on enterprise requirements

### **For Enterprise Teams**

1. Plan integration with enterprise quality workflows
1. Review dashboard and reporting requirements
1. Prepare for migration from current quality tools
1. Consider pilot deployment after transformation

---

## Support During Transformation

- **Issues**: Report via GitHub Issues with "transformation" label
- **Questions**: Use GitHub Discussions for transformation-related questions
- **Updates**: Watch repository for transformation progress updates
- **Contributing**: See transformation roadmap in TODO.md for contribution opportunities

---

**NOTE**: This quick start guide describes the intended functionality. Current
implementation has significant gaps requiring the transformation outlined in TODO.md.
The excellent architectural foundations suggest 2-3 weeks focused development will
achieve full functionality.

**VISION**: FLEXT Quality will become the premier enterprise code quality platform,
absorbing workspace functionality and providing unified interfaces to Python's best
quality tools while maintaining zero-tolerance quality enforcement.

## Related Documentation

**Within Project**:

- [Architecture](architecture/README.md) - Architecture and design patterns
- [API Reference](api-reference/README.md) - Generated API documentation
- [Examples](https://github.com/flext-sh/flext-quality/tree/0.12.0-dev/examples) -
  Working code examples

**Across Projects**:

- [flext-core Foundation](https://github.com/flext-sh/flext/tree/0.12.0-dev/flext-core/docs/architecture/overview.md) -
  Clean architecture and CQRS patterns
- [flext-core Service Patterns](https://github.com/flext-sh/flext/tree/0.12.0-dev/flext-core/docs/guides/service-patterns.md) -
  Service patterns and dependency injection
- [FLEXT Workspace Documentation](https://github.com/flext-sh/flext-quality/blob/0.12.0-dev/README.md) -
  Ecosystem overview

**External Resources**:

- [PEP 257 - Docstring Conventions](https://peps.python.org/pep-0257/)
- [Google Python Style Guide](https://google.github.io/styleguide/pyguide.html)
