---
name: lifestyle-kol-research
version: 0.3.0
---
# lifestyle-kol-research

## Purpose
Search lifestyle creators on YouTube, TikTok and Instagram using NoxInfluencer MCP. Apply one shared rule set across agents and export `nox-creators.json` plus Excel.

## Run inputs
Ask for target number (required), tiers (optional; default all), and tags (optional; default all). The target is combined across selected platforms, not per platform. Default platforms: YouTube, TikTok, Instagram. Do not force equal distribution. A multi-tag creator counts once.

## Tiers
- Tier 1: >= 1,000,000 followers
- Tier 2: 100,000–999,999
- Tier 3: 10,000–99,999
- Under 10,000: Rejected

## Tags
`grwm`, `daily_vlog`, `clean_with_me`, `cozy_life`, `routines`, `study_with_me`, `aesthetic`, `makeup_tutorial`, `cook`, `beauty`.
Assign a tag if the creator's recent content includes the topic. No minimum percentage is required. Multiple tags are allowed; count the creator once. Nox tags/keywords are discovery signals; use recent content evidence when needed. Bio-only evidence is insufficient.

## Hard qualification rules
Every creator, regardless of tag, must satisfy ALL:
1. Followers >= 10,000 and within selected tiers.
2. Average views across the latest 10 content items >= 8,000.
3. At least one actual content item published within the last 90 days.
4. At least one selected tag supported by recent content.
**Universal threshold: 8,000 for every tag, including Beauty.** Beauty is a normal tag, not a separate threshold. Any creator below 8,000 latest-10 average is Rejected and excluded from delivery. This is an average threshold, not a requirement that every individual post reaches 8,000.

Engagement rate is recorded without a minimum. Region and language are unrestricted unless user specifies otherwise.

## Nox search
Call `creator_search` separately per platform. `platform` is required and single-valued. Preserve all filters during pagination and pass `search_after` unchanged.
- `data.items[].id` is encrypted BFF creator_id for Nox lookup, not raw platform `channel_id`.
- `nickname` is masked; never treat as real account name.
- Use `followers`, `engagement_rate`, `country`, `language`, `tags`, `avg_views`, `has_email`.
- `avg_views` is latest-10 average. YouTube may also return `avg_views_shorts` and `avg_views_normal`, possibly null. Default to overall `avg_views`; use category values only if user explicitly asks for that content type and the field exists.
- `has_email` is a signal, not an email address.
- Search may not return profile URL; profile response may contain `channel_url`, possibly empty.
- Never infer missing identity, URL, email, date or cross-platform follower count.

## Activity
First use `published_within_days=90` in search where supported. If the result does not clearly establish a recent publication date, call `creator_content` only for that ambiguous candidate and within approved budget. Actual publication date is required; profile edits and index refreshes do not count. If still unclear, Needs Review. If reliable evidence shows no post in the window, Rejected. The parameter is a relative window, not an arbitrary date range.

## Statuses
- Qualified: all hard rules satisfied with evidence.
- Needs Review: required evidence missing/ambiguous; not delivered and not counted.
- Rejected: clear failure of a hard rule.
Never relax standards to meet target.

## Detail calls
Only call `creator_profile` for Qualified creators. Use `creator_name` and `channel_url` if returned; otherwise leave blank. Do not profile Needs Review or Rejected. Call `creator_content` only when activity date is unclear. Search and profile detail averages may use different samples; do not silently substitute one for the other. Audience tools require separate request and approval.

## Email phase (separate approval)
After qualification/profile enrichment, count Qualified creators; recheck quota, live price and contact limits; show exact scope and maximum/unknown cost; obtain explicit approval. Discover current `get_creator_contacts` schema at runtime; do not invent parameters or response fields. Attempt all Qualified creators in approved scope. Missing addresses remain blank. Never call contacts for Needs Review/Rejected. `has_email` is not the address. If cost/limits cannot be established, explain uncertainty and ask before proceeding.

## Credit approval (mandatory before every billable operation)
1. Call free `quota`; inspect execution_available, limitation_reason and remaining credits.
2. Call free `list_tool_pricing` with `action="creator_search"` and query relevant actions as needed.
3. Estimate maximum for all platforms, pages/page_size, returned-creator search billing, Qualified profiles and ambiguous-date content calls.
4. Show quota, execution permission, live unit prices, planned calls/pages, max cost and unknowns.
5. Wait for explicit approval.
6. Approval only covers stated scope and maximum. Extra pages/details/content/contact calls require renewed approval if outside scope.
7. Balance does not guarantee execution permission.
8. If maximum cannot be reliably estimated, say so and ask.
Reference prices in the supplied schema (not constants): search 0.15 credits/returned creator; profile 0.4/call; content 0.4/call; audience 0.6/call; contacts 1/call plus possible separate contact quota. Always query live pricing.

## Deduplication
Primary key `(platform, creator_id)`. Fallback normalized platform URL/handle. Merge same-platform records and tags; count once. Different platforms remain separate.

## Excel
Create `Qualified Creators` and create `Needs Review` only when needed. Qualified columns in exact order:
1 序号
2 平台
3 Tier
4 creator_id
5 账号
6 主页链接
7 粉丝量
8 互动率(%)
9 地区
10 语言
11 平均播放_近10条
12 邮箱
13 备注
14 内容标签
15 数据更新时间
Do not include cross-platform follower counts. Convert engagement ratio to percent. Email blank until separately approved. Unknown fields blank. Needs Review never appears in Qualified sheet.

## JSON
Export `nox-creators.json`; keep `has_email_signal` separate from `email_address`. Preserve run and credit approval metadata. Never export credentials, tokens, cookies or passwords.

## Agent compatibility
- Claude CLI: direct MCP if this local instance is connected and authorized.
- WorkBuddy: direct only after independently configuring and authorizing its Nox connector/MCP. Claude's local connection is not shared automatically.
- GPT: JSON/CSV file import/export is baseline. Direct MCP only if the actual GPT environment supports it and the user configures it. Do not claim universal direct access.
- Other agents: generic MCP guide; if unsupported, use a connected agent to export JSON/CSV.
Core rules must not depend on agent-specific tool names/UI.

## Security
Prefer individual Nox authorization. Team-managed account is optional only with organizational permission, named operators, budgets and auditability. Never embed credentials in Skill/ZIP/config/examples/source control. Use secure credential store or provider-documented local mechanism. Do not log secrets. Minimal allowlist: quota, list_tool_pricing, creator_search; enable profile/content only as needed; contacts only after separate approval. Keep CRM/campaign/write/delete disabled. Do not assume credentials/connections transfer across agents.

## Completion report
Report target vs actual Qualified, counts by platform/Tier, Needs Review/Rejected counts, email phase approval/completion, actual credits if reported, and limitations.
