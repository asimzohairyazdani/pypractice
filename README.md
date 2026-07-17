================================================================================
              TENSAI TESTING NG - API TEST AUTOMATION PLATFORM
                      ARCHITECTURE & AGENT FLOW
================================================================================

Platform: Enterprise AI-powered API Test Automation
Tech Stack: FastAPI + Azure AI Foundry Agents + Python
AI Model: Azure OpenAI (GPT-4o via Azure AI Projects SDK)

================================================================================
                         HIGH-LEVEL ARCHITECTURE
================================================================================

┌─────────────────────────────────────────────────────────────────────────────┐
│                          USER INPUT LAYER                                    │
│                                                                             │
│   ┌──────────┐  ┌──────────────┐  ┌──────────────┐  ┌──────────────────┐  │
│   │ JIRA URL │  │ Swagger/     │  │ File Upload  │  │ Plain Text /     │  │
│   │ /Ticket  │  │ OpenAPI URL  │  │ (PDF, DOCX,  │  │ Requirements     │  │
│   │          │  │              │  │  Excel, YAML)│  │                  │  │
│   └────┬─────┘  └──────┬───────┘  └──────┬───────┘  └────────┬─────────┘  │
│        │                │                 │                    │            │
└────────┼────────────────┼─────────────────┼────────────────────┼────────────┘
         │                │                 │                    │
         └────────────────┴─────────────────┴────────────────────┘
                                    │
                                    ▼
┌─────────────────────────────────────────────────────────────────────────────┐
│                                                                             │
│                    AGENT 1: INTAKE AGENT                                     │
│                                                                             │
└──────────────────────────────────┬──────────────────────────────────────────┘
                                   │
                                   ▼
┌─────────────────────────────────────────────────────────────────────────────┐
│                                                                             │
│               AGENT 2: DOCUMENT UPDATE AGENT                                 │
│                   (Enrichment & Gap-Filling)                                │
│                                                                             │
└──────────────────────────────────┬──────────────────────────────────────────┘
                                   │
                                   ▼
┌─────────────────────────────────────────────────────────────────────────────┐
│                                                                             │
│            AGENT 3: API TEST CASE AUTHOR AGENT                               │
│               (Gherkin BDD Test Case Generation)                            │
│                                                                             │
└──────────────────────────────────┬──────────────────────────────────────────┘
                                   │
                                   ▼
┌─────────────────────────────────────────────────────────────────────────────┐
│                                                                             │
│          AGENT 4: REVIEW & APPROVE FLOW                                      │
│       (User-Driven Test Case Review & Approval)                             │
│                                                                             │
│         User reviews generated test cases with a prompt                     │
│         and approves/selects test cases for script generation               │
│                                                                             │
└──────────────────────────────────┬──────────────────────────────────────────┘
                                   │ (Approved test cases)
                                   ▼
┌─────────────────────────────────────────────────────────────────────────────┐
│                                                                             │
│         AGENT 5: TEST SCRIPT GENERATION AGENT                                │
│            (pytest Script Generation)                                        │
│                                                                             │
└──────────────────────────────────┬──────────────────────────────────────────┘
                                   │
                                   ▼
┌─────────────────────────────────────────────────────────────────────────────┐
│                                                                             │
│          AGENT 6: TEST DATA GENERATION AGENT                                 │
│           (Realistic Test Data Row Generation)                              │
│                                                                             │
└──────────────────────────────────┬──────────────────────────────────────────┘
                                   │
                                   ▼
┌─────────────────────────────────────────────────────────────────────────────┐
│                          OUTPUT LAYER                                         │
│                                                                             │
│   ┌───────────────┐  ┌──────────────┐  ┌───────────┐  ┌───────────────┐   │
│   │ pytest Scripts│  │  conftest.py  │  │ Test Data │  │ Environment   │   │
│   │ (per test     │  │  & Fixtures   │  │ (JSON/CSV)│  │ Config (YAML) │   │
│   │   case)       │  │              │  │           │  │               │   │
│   └───────────────┘  └──────────────┘  └───────────┘  └───────────────┘   │
│                                                                             │
└─────────────────────────────────────────────────────────────────────────────┘


================================================================================
                     DETAILED AGENT DESCRIPTIONS
================================================================================

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
AGENT 1: INTAKE AGENT
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Purpose:
  The first agent in the pipeline. Accepts any form of user input and
  intelligently detects, fetches, and structures all relevant artifacts
  into a unified requirements format for downstream agents.

Input Types Supported:
  • JIRA URL or Ticket Key (e.g., AJ-55, https://jira.company.com/browse/PROJ-123)
  • Swagger/OpenAPI URL (JSON or YAML)
  • File Uploads (PDF, DOCX, Excel, YAML, JSON, plain text)
  • Plain Text Requirements (free-form description with embedded links)

Capabilities:
  • Auto-detects input type using pattern matching
  • Fetches JIRA tickets with full description, acceptance criteria, comments
  • Downloads and parses Swagger/OpenAPI specifications
  • Supports multi-protocol APIs: REST, GraphQL, gRPC, SOAP, AsyncAPI/Message Queues
  • Extracts embedded URLs from free text (Swagger links inside JIRA tickets, etc.)
  • Parses uploaded documents (PDF via PyPDF2/pdfplumber, DOCX, Excel, YAML)
  • Enriches requirements with linked artifacts found in any text content
  • Produces API type coverage matrix (protocol, spec format, test coverage areas)

Output:
  • Structured requirements_data dict containing:
    - user_story, acceptance_criteria, functional/non-functional requirements
    - swagger_specs, soap_specs, graphql_specs, grpc_specs, asyncapi_specs
    - api_types_detected, api_type_coverage matrix
    - enriched_description with all linked artifact summaries
    - gaps identified in the input (missing info, unclear specs)
    - Analysis summary of the intake processing

Key Technical Details:
  • Uses Azure AI Foundry Agent with custom instructions
  • Leverages tools: ArtifactIntakeTool, DocumentEmbeddingTool, JiraIntegrationTool
  • Multi-protocol URL extraction (Swagger, WSDL, .proto, .graphql, AsyncAPI)
  • Enrichment pipeline: JIRA → nested Swagger → nested SOAP/GraphQL/gRPC/AsyncAPI

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
AGENT 2: DOCUMENT UPDATE AGENT
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Purpose:
  Takes the original uploaded document content along with the Intake Agent's
  feedback (identified gaps, missing details) and generates an enriched
  version of the document that addresses all shortcomings.

When Triggered:
  • When the Intake Agent identifies gaps in the uploaded documentation
  • When API specs are incomplete or missing endpoint details
  • When acceptance criteria are vague or insufficient for test generation

Input:
  • Original document content (extracted text)
  • Document metadata (file_name, file_type, project_name)
  • Full Intake Agent analysis (gaps, summary, API specs)

Capabilities:
  • Analyzes gaps identified by the Intake Agent
  • Generates enriched document content in markdown format
  • Adds missing endpoint details, error response schemas, auth flows
  • Clarifies vague acceptance criteria with concrete testable conditions
  • Preserves original document structure and style
  • Tracks all changes with a changes_summary list
  • Provides confidence_score for the update quality

Output:
  • updated_content: New enriched document (markdown format)
  • changes_summary: List of improvements made
  • updated_sections: Which sections were modified
  • confidence_score: 0.0 to 1.0 quality confidence
  • version: Document version number (incremented)

Key Technical Details:
  • Creates a dedicated Azure AI Agent per update request
  • Passes structured input: original doc + intake feedback + API specs summary
  • Cleans up agent instance after completion

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
AGENT 3: API TEST CASE AUTHOR AGENT
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Purpose:
  Generates comprehensive Gherkin BDD test cases based on the analysis
  summary of the approved document and the user's prompt/guidance.
  The user prompt drives what test cases are generated — the agent focuses
  on the endpoints/scenarios the user specifies.

Input:
  • Analysis summary of the approved document (from Intake + Document Update)
  • User prompt: Free-text guidance specifying what to generate
    (e.g., "Generate test cases for POST /orders and GET /orders/{id}")

Capabilities:
  • Generates Gherkin BDD test cases (Given/When/Then format)
  • User prompt-driven generation: The LLM scopes test case creation to
    what the user asks for in their prompt
  • Multi-protocol support:
    - REST: CRUD, pagination, filtering, error handling
    - GraphQL: Queries, mutations, subscriptions, fragments
    - gRPC: Unary, streaming, bidirectional RPC
    - SOAP: WS-Security, MTOM, message validation
    - Message Queues: Produce/consume, ordering, DLQ
  • Covers positive, negative, edge cases, security, and performance scenarios
  • Protocol-aware normalization of method, operation, and metadata fields

Output (per test case):
  • test_case_id: Unique identifier (e.g., API_TC_LOGIN_001)
  • title: Human-readable test name
  • description: What the test validates
  • gherkin: { given, when, then } BDD steps
  • priority: Critical/High/Medium/Low
  • category: functional/security/performance/edge-case
  • test_type: functional, negative, boundary, etc.
  • traceability: Link back to requirement/acceptance criteria
  • metadata:
    - api_type, endpoint, operation, method
    - preconditions, request_headers, request_body
    - expected_status_code, expected_response
    - message_payload (for Message Queues)

Key Technical Details:
  • User prompt scoping: Single agent call where LLM focuses on endpoints
    and scenarios specified in the user's guidance
  • Protocol authoring hints built from spec details (GraphQL ops, gRPC RPCs, etc.)
  • Normalization of api_type, method, and operation across all protocols

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
AGENT 4: REVIEW & APPROVE FLOW
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Purpose:
  Provides a user-driven review and approval step for the generated test
  cases. The user reviews the test cases, provides a prompt with feedback
  or approval instructions, and selects which test cases to approve for
  script generation.

How It Works:
  • The generated test cases are presented to the user for review
  • The user provides a prompt (e.g., "Approve all", "Remove TC-003,
    update TC-005 to include auth header validation", etc.)
  • The user selects/approves specific test cases to proceed
  • Only approved test cases move to the next stage (script generation)

Input:
  • Generated test cases from the Test Case Author Agent
  • User prompt: Review feedback, approval/rejection instructions

Output:
  • Approved test cases: The subset of test cases selected by the user
  • Any modifications applied based on user feedback

Key Points:
  • This is a user-controlled gate — not an automated scoring system
  • The user decides which test cases are good enough for automation
  • Feedback can trigger regeneration or modification of specific test cases
  • Ensures human oversight before committing to script generation

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
AGENT 5: TEST SCRIPT GENERATION AGENT
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Purpose:
  Takes the approved test cases (selected by the user in the Review &
  Approve step) and generates a runnable Python pytest automation script
  for each test case. Produces complete test infrastructure including
  fixtures, test data, and environment configuration.

Input:
  • Approved test cases: Only the test cases the user selected/approved
  • Framework configuration: Language (Python), framework (pytest),
    auth type, project name

What It Generates (per test case):
  • One pytest test script file per approved test case
  • Each script contains:
    - pytest function with descriptive name
    - Proper assertions and status code checks
    - Parametrize decorators for data-driven testing
    - Markers for categorization (@pytest.mark.smoke, etc.)
    - Request setup with headers, body, auth

Supporting Artifacts (shared across test cases):
  • conftest.py: Auth token fixtures, base URL config, logging
  • Payload factories: Reusable request body builders
  • Test data stubs: JSON payloads for positive/negative scenarios
  • Environment config: Base URL, auth endpoints, timeouts per environment

Output Structure:
  • generated_scripts[]: One file per test case (file_path, content, test_case_id)
  • fixtures[]: Shared fixture files (conftest.py, factories)
  • test_data[]: Test data JSON files
  • environment_config: YAML config for target environments
  • diff_summary: Overview of all files created

Code Quality Features:
  • Auto-repair of common LLM code issues:
    - f-string nested quote fixes
    - json.loads("{...}") unwrapping
    - pytest typo corrections (pyteest → pytest)
    - Fixture scope mismatch resolution
    - Marker-on-fixture removal
  • Syntax validation via compile() before writing to disk
  • Path normalization (all output under generated_test_scripts/)

Key Technical Details:
  • Generates one script per approved test case
  • Files written to src/generated_test_scripts/{project_name}/{api_type}/
  • JSON repair strategies for malformed LLM responses
  • Syntax auto-repair ensures all generated scripts are valid Python

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
AGENT 6: TEST DATA GENERATION AGENT
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Purpose:
  Generates realistic, execution-ready test data rows for each test case.
  Supports reference file uploads (Excel, CSV, YAML, JSON) to guide data
  patterns and ensure domain-relevant values.

Input:
  • test_cases: Test cases requiring data generation
  • prompt: User guidance for data characteristics
  • requested_rows: Number of data rows per test case
  • reference_data: Optional uploaded reference file (Excel/CSV/YAML/JSON)
  • scope_type: all_suites / specific test cases
  • prompt_targeted_ids: Specific test case IDs from user prompt

Capabilities:
  • Generates N rows of realistic test data per test case
  • Infers required fields from:
    - URL path parameters ({id}, {sku})
    - Request headers (non-standard ones)
    - Request body JSON schema
    - Metadata (query_params, path_params, body_fields)
  • Reference file support:
    - Excel (.xlsx/.xlsm): Multi-sheet parsing, all sheets included
    - YAML/JSON: Structured data arrays
    - CSV: Tabular data with headers
    - TXT: Plain text reference (first 2000 chars)
  • Validates row counts: ensures exact requested_rows per test case
  • Extracts test case IDs from user prompts for targeted generation

Output (per row):
  • test_case_db_id: UUID linking back to database record
  • test_case_id: Human-readable test case identifier
  • row_index: Row number (1-based)
  • row_data: Dict of field_name → value pairs (realistic, typed data)

Key Technical Details:
  • Reference data trimmed to 50 rows per sheet to stay within token limits
  • Strict validation: Error raised if row count doesn't match request
  • JSON serialization for datetime, Decimal, UUID types
  • Supports targeted generation for specific test cases via user prompt


================================================================================
                       COMPLETE PIPELINE FLOW
================================================================================

Step 1: USER INPUT
  │  User provides: JIRA URL, Swagger URL, file upload, or plain text
  │
  ▼
Step 2: INTAKE AGENT
  │  • Detects input type
  │  • Fetches/parses all artifacts (JIRA, Swagger, uploaded docs)
  │  • Structures requirements into unified format
  │  • Produces analysis summary with identified gaps
  │
  ▼
Step 3: DOCUMENT UPDATE AGENT (conditional)
  │  • Triggered when intake identifies gaps in documentation
  │  • Generates enriched document addressing all identified gaps
  │  • Adds missing endpoint details, clarifies acceptance criteria
  │  • Returns updated content with change tracking
  │
  ▼
Step 4: API TEST CASE AUTHOR AGENT
  │  • Takes analysis summary of the approved document + user prompt
  │  • User prompt drives which endpoints/scenarios to cover
  │  • Generates Gherkin BDD test cases based on user guidance
  │  • Multi-protocol: REST, GraphQL, gRPC, SOAP, Message Queues
  │
  ▼
Step 5: REVIEW & APPROVE (User-Driven)
  │  • User reviews generated test cases
  │  • User provides prompt with feedback/approval
  │  • User selects which test cases to approve
  │  • Only approved test cases proceed to script generation
  │
  ▼ (Approved test cases only)
Step 6: TEST SCRIPT GENERATION AGENT
  │  • Takes the approved/selected test cases
  │  • Generates one pytest script per approved test case
  │  • Generates: conftest.py, fixtures, env config
  │  • Auto-repairs common LLM syntax issues
  │  • Writes all files to generated_test_scripts/ directory
  │
  ▼
Step 7: TEST DATA GENERATION AGENT
  │  • Generates realistic test data rows for each test case
  │  • Supports reference file uploads for domain-specific data
  │  • Outputs structured row_data ready for parametrized tests
  │
  ▼
Step 8: EXECUTION-READY OUTPUT
     • Complete pytest test suite with:
       - One test script per approved test case
       - Shared fixtures and conftest.py
       - Test data files (JSON)
       - Environment configuration (YAML)
       - Ready to execute: pytest generated_test_scripts/


================================================================================
                     SUPPORTED API PROTOCOLS
================================================================================

┌─────────────────┬─────────────────────────┬────────────────────────────────┐
│ Protocol        │ Spec Format             │ Test Coverage Areas            │
├─────────────────┼─────────────────────────┼────────────────────────────────┤
│ REST            │ OpenAPI 3.x, Swagger 2.0│ CRUD, pagination, filtering,   │
│                 │                         │ error handling, auth           │
├─────────────────┼─────────────────────────┼────────────────────────────────┤
│ GraphQL         │ SDL Schema,             │ Queries, mutations,            │
│                 │ Introspection           │ subscriptions, fragments       │
├─────────────────┼─────────────────────────┼────────────────────────────────┤
│ gRPC            │ .proto files            │ Unary, streaming,              │
│                 │                         │ bidirectional RPC              │
├─────────────────┼─────────────────────────┼────────────────────────────────┤
│ SOAP            │ WSDL, XSD              │ WS-Security, MTOM,             │
│                 │                         │ message validation             │
├─────────────────┼─────────────────────────┼────────────────────────────────┤
│ Message Queues  │ AsyncAPI, Avro,         │ Produce/consume, ordering,     │
│                 │ JSON Schema             │ DLQ handling                   │
└─────────────────┴─────────────────────────┴────────────────────────────────┘


================================================================================
                     TECHNOLOGY STACK
================================================================================

Runtime & API:
  • FastAPI + Uvicorn (ASGI web server)
  • Python 3.10+

AI & Agent Platform:
  • Azure AI Projects SDK (AIProjectClient)
  • Azure AI Agents (create, thread, run, message pattern)
  • Azure OpenAI (GPT-4o model)
  • Azure AI Search (RAG / embeddings for context enrichment)

Authentication:
  • Azure Identity (DefaultAzureCredential)
  • Credential preference: Azure CLI

Integrations:
  • JIRA (REST API for ticket fetching)
  • Swagger/OpenAPI (spec parsing and endpoint extraction)
  • WSDL/SOAP (XML spec parsing)
  • GraphQL (SDL/introspection schema parsing)
  • gRPC (protobuf definition parsing)
  • AsyncAPI (event-driven spec parsing)

File Processing:
  • PyPDF2, pdfplumber (PDF extraction)
  • python-docx (Word documents)
  • openpyxl (Excel workbooks)
  • PyYAML (YAML config and specs)

Testing Framework:
  • pytest (test runner)
  • pytest-html (HTML reports)
  • pytest-mock (mocking)
  • pytest-cov (coverage)

Configuration:
  • python-dotenv (.env files)
  • PyYAML (config.yaml)


================================================================================
                     KEY DESIGN PRINCIPLES
================================================================================

1. SEQUENTIAL AGENT PIPELINE
   Each agent has a clear responsibility and passes structured output to the next.
   Quality is ensured at each stage before proceeding.

2. USER-DRIVEN CONTROL
   • User prompt drives test case generation (what to test)
   • User reviews and approves test cases before script generation
   • Human-in-the-loop at critical decision points

3. MULTI-PROTOCOL FROM DAY ONE
   Every agent handles REST, GraphQL, gRPC, SOAP, and Message Queues.
   Protocol-specific normalization and handling at each stage.

4. ONE SCRIPT PER TEST CASE
   Script generation produces an individual pytest file for each approved
   test case, keeping scripts focused, maintainable, and independently runnable.

5. SELF-HEALING CODE GENERATION
   • Syntax validation via compile() before writing
   • Auto-repair of known LLM code generation patterns
   • JSON repair for malformed agent responses

6. DOCUMENT ENRICHMENT BEFORE GENERATION
   Gaps in input documentation are addressed by the Document Update Agent
   before test cases are generated, ensuring higher quality output.

================================================================================
                         END OF DOCUMENT
================================================================================
