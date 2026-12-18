# ClaimsTriage

This proof of concept condenses customer messages into one sentence to reduce the text that needs to be read before classification. It does not implement a claims decision or routing workflow. Owner: Claims Operations.

## Deployments

| Environment | AWS Bedrock AgentCore runtime | Snowflake objects |
|---|---|---|
| dev  | ClaimsTriageAgentCore_dev | DEV_DB.CLAIMS.CLAIMSTRIAGE_AGENT |
| test | ClaimsTriageAgentCore_tst | TEST_DB.CLAIMS.CLAIMSTRIAGE_AGENT |
| prod | ClaimsTriageAgentCore_prd | PROD_DB.CLAIMS.CLAIMSTRIAGE_AGENT |

- Container image (ECR): claimstriage-agent
- Infrastructure stack: claimstriage-<env>

## AI models

Anthropic Claude via the Anthropic API.

- Primary model and version: claude-sonnet-5-5 (configured)
- Additional models and versions: None

## What it does

The summariser sends the full customer message to Anthropic and returns a one-sentence summary to its caller. A separate rule-based stub returns a positive or neutral label for input text; the repository does not wire the summary into the classifier or show who uses either output.

## Governance

- Technical owner: Jerry Jose
- Business owner: Sam Taylor
- Implementation type: Platform-Enabled
- AI system type: Generative AI
- Third-party suppliers: Anthropic

## Data

- Data sources: Customer message text supplied to the summariser; the upstream source is not shown.
- Retrieval sources: None
- Personal or protected data: Yes
- Data type: Personal information
- Supplied to Helia by a customer: Yes
- Hosting region: AWS ap-southeast-2 (Sydney); Anthropic API (United States)
- Processing outside Australia: Limited offshore use
- How the data is used: Limited and contained use

## Human oversight and actions

- Human oversight: Human-in-the-loop
- Who reviews the output: Claims triage officers
- What they check: The summary matches the original message before they classify it
- When they must escalate: A summary that drops or changes a key fact goes to the claims team lead
- If the output is wrong: The officer works from the full message and reports the summary
- Who can stop or override: Claims operations manager
- Actions in other systems: No

## Tools and APIs

- Uses MCP or another tool/API protocol: Yes
- Tool: Anthropic Messages API, used to generate a one-sentence summary.
- Data it can access: Receives the full customer message in the prompt; no access to source records is implemented.
- Can write to or change another system: No
- Authentication and permissions: The SDK uses API-key authentication and requests model inference; the key's permission scope is not shown.
- Human approval before tool execution: Not required by the code; the summariser calls the API as soon as it is invoked.
- Logging and reversal: No application-level logging, cancellation or reversal of the request is implemented; provider-side logging and retention follow Anthropic's API terms.

## Risk screening

- Uses or creates customer, personal or highly protected data: Yes. The summariser sends customer message text to Anthropic and generates a summary from it.
- Interacts directly with customers, the public or third parties: No. The code has no external user interface or messaging flow; its supplier API call is described above.
- Makes decisions or takes actions without human involvement: No. A claims triage officer reads every summary before acting.
- Makes or materially influences decisions that affect people: No. The summary only saves reading time; officers decide from the full message.
- Outputs used for statutory, regulatory or compliance purposes: No. Summaries are not used in any reporting.
- Difficult to challenge, reverse or remediate if wrong: No. The original message is always kept, so a wrong summary is simply ignored.
- Designed for multiple purposes or easily adapted beyond its intended use: No. The prompt is fixed to one-sentence summaries of customer messages.
- Involves training, fine-tuning or creating a model: No. The code calls an existing model for inference only.
