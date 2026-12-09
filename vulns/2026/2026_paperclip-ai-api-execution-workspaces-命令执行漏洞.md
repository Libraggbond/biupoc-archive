---
title: Paperclip AI /api/execution-workspaces 命令执行漏洞
cve: ''
severity: 严重
type: 命令执行,热点
vendor: ''
product: Paperclip AI
published: '2026-04-17'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/noa8AvQjSl1T7Hs5xBs6Q_jYGpfhvxVJt0kGbmYU8FPXuAEHB8gCGO213zgz9oZjnq-OPzvZRfL_PAKSuye6J0LKnuxBKFTOb6WPq5LTkmgfriDL
references:
- https://github.com/paperclipai/paperclip/security/advisories/GHSA-w8hx-hqjv-vjcq
- https://github.com/advisories/GHSA-vr7g-88fq-vhq3
- https://github.com/paperclipai/paperclip/security/advisories/GHSA-265w-rf2w-cjh4
- https://www.miggo.io/vulnerability-database/cve/GHSA-vr7g-88fq-vhq3
- https://securityonline.info/paperclip-ai-vulnerability-rce-cross-tenant-takeover/
- https://vulert.com/vuln-db/paperclip--os-command-injection-via-execution-workspace-cleanupcommand
- https://raxe.ai/labs/advisories/RAXE-2026-054
- https://www.thehackerwire.com/paperclip-rce-unauthenticated-remote-code-execution-via-six-api-calls/
- https://github.com/paperclipai/paperclip/security/advisories/GHSA-68qg-g8mg-6pr7
- https://github.com/paperclipai/paperclip/issues/883
---

# Paperclip AI /api/execution-workspaces 命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/noa8AvQjSl1T7Hs5xBs6Q_jYGpfhvxVJt0kGbmYU8FPXuAEHB8gCGO213zgz9oZjnq-OPzvZRfL_PAKSuye6J0LKnuxBKFTOb6WPq5LTkmgfriDL) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：命令执行,热点
- **影响产品**：Paperclip AI
- **收录日期**：2026-04-17
- **PoC 状态**：Not yet public

## 描述

Paperclip AI 是一款AI驱动的开发平台。其执行工作空间生命周期中存在严重的命令执行漏洞。攻击者可通过 PATCH /api/execution-workspaces/:id 端点将任意Shell命令注入到 cleanupCommand 字段中。当工作空间被归档时，服务器会通过 child_process.spawn() 原样执行该命令，且无任何输入验证。在 local_trusted 模式（桌面安装默认模式）下，该漏洞无需任何认证即可利用。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/paperclipai/paperclip/security/advisories/GHSA-w8hx-hqjv-vjcq
- https://github.com/advisories/GHSA-vr7g-88fq-vhq3
- https://github.com/paperclipai/paperclip/security/advisories/GHSA-265w-rf2w-cjh4
- https://www.miggo.io/vulnerability-database/cve/GHSA-vr7g-88fq-vhq3
- https://securityonline.info/paperclip-ai-vulnerability-rce-cross-tenant-takeover/
- https://vulert.com/vuln-db/paperclip--os-command-injection-via-execution-workspace-cleanupcommand
- https://raxe.ai/labs/advisories/RAXE-2026-054
- https://www.thehackerwire.com/paperclip-rce-unauthenticated-remote-code-execution-via-six-api-calls/
- https://github.com/paperclipai/paperclip/security/advisories/GHSA-68qg-g8mg-6pr7
- https://github.com/paperclipai/paperclip/issues/883
