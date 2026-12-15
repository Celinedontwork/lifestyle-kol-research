# Nox MCP setup
The supplied Nox schema confirms creator_search, creator_profile, creator_content, quota and list_tool_pricing contracts. Contact retrieval must be discovered from its live schema at runtime. The supplied schema does not establish a verified remote endpoint, transport URL or OAuth registration details. Obtain official connection instructions from Nox; do not invent endpoint values.

1. Sign in through Nox's official service.
2. Obtain the official MCP endpoint/transport and client instructions.
3. Configure MCP in the target agent using that agent's official documentation.
4. Authorize as the account owner.
5. Verify the required tools and live schemas.
6. Run free quota and pricing preflight.
7. Obtain explicit approval before billable actions.

MCP auth depends on transport. Official MCP documentation distinguishes local stdio credential handling from remote HTTP authorization. Follow provider instructions: https://modelcontextprotocol.io/specification/2025-11-25/basic/authorization

Prefer personal authorization. A team account requires organizational permission, named operators, budget controls and auditability. Never put passwords in this Skill or ZIP.
