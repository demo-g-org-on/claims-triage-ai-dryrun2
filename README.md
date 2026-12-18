# TO CONFIRM

This proof of concept condenses customer messages into one sentence to reduce the text that needs to be read before classification. It does not implement a claims decision or routing workflow. Owner: TO CONFIRM.

## Deployments

| Environment | AWS Bedrock AgentCore runtime | Snowflake objects |
|---|---|---|
| dev  | TO CONFIRM | TO CONFIRM |
| test | TO CONFIRM | TO CONFIRM |
| prod | TO CONFIRM | TO CONFIRM |

- Container image (ECR): TO CONFIRM
- Infrastructure stack: TO CONFIRM

## AI models

Anthropic Claude via the Anthropic API.

- Primary model and version: claude-sonnet-5-5 (configured)
- Additional models and versions: None

## What it does

The summariser sends the full customer message to Anthropic and returns a one-sentence summary to its caller. A separate rule-based stub returns a positive or neutral label for input text; the repository does not wire the summary into the classifier or show who uses either output.

## Governance

- Technical owner: TO CONFIRM
- Business owner: TO CONFIRM
- Implementation type: Platform-Enabled
- AI system type: Generative AI
- Third-party suppliers: Anthropic

## Data

- Data sources: Customer message text supplied to the summariser; the upstream source is not shown.
- Retrieval sources: None
- Personal or protected data: Yes
- Data type: TO CONFIRM
- Supplied to Helia by a customer: TO CONFIRM
- Hosting region: TO CONFIRM
- Processing outside Australia: TO CONFIRM
- How the data is used: TO CONFIRM

## Human oversight and actions

- Human oversight: TO CONFIRM
- Who reviews the output: TO CONFIRM
- What they check: TO CONFIRM
- When they must escalate: TO CONFIRM
- If the output is wrong: TO CONFIRM
- Who can stop or override: TO CONFIRM
- Actions in other systems: No

## Tools and APIs

- Uses MCP or another tool/API protocol: Yes
- Tool: Anthropic Messages API, used to generate a one-sentence summary.
- Data it can access: Receives the full customer message in the prompt; no access to source records is implemented.
- Can write to or change another system: No
- Authentication and permissions: The SDK uses API-key authentication and requests model inference; the key's permission scope is not shown.
- Human approval before tool execution: Not required by the code; the summariser calls the API as soon as it is invoked.
- Logging and reversal: No application-level logging, cancellation or reversal of the request is implemented; provider-side logging and retention are TO CONFIRM.

## Risk screening

- Uses or creates customer, personal or highly protected data: Yes. The summariser sends customer message text to Anthropic and generates a summary from it.
- Interacts directly with customers, the public or third parties: No. The code has no external user interface or messaging flow; its supplier API call is described above.
- Makes decisions or takes actions without human involvement: TO CONFIRM. The code generates a summary and a separate label but does not show how either is used.
- Makes or materially influences decisions that affect people: TO CONFIRM. No downstream decision process is shown.
- Outputs used for statutory, regulatory or compliance purposes: TO CONFIRM. No downstream reporting use is shown.
- Difficult to challenge, reverse or remediate if wrong: TO CONFIRM. No downstream correction process is shown.
- Designed for multiple purposes or easily adapted beyond its intended use: TO CONFIRM. The prompt is fixed, but the message input is free text and usage controls are not shown.
- Involves training, fine-tuning or creating a model: No. The code calls an existing model for inference only.
