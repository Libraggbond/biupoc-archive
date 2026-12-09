---
title: AstrBot /api/auth/login 默认口令漏洞
cve: ''
severity: 中危
type: 默认口令
vendor: ''
product: AstrBot
published: '2025-08-22'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/7yW19OEBhKdwfbvwQCmOPRKwrFvoSa0S8yEW00X_sSeVOhcCUcGxaPvzWqXgfLgo0W3H1Or4fvCfVAEnRnvSPdizCfoG
references:
- https://github.com/AstrBotDevs/AstrBot/issues/8117
- https://www.sentinelone.com/vulnerability-database/cve-2026-7579/
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/default-logins/astrbot-default-login.yaml
- https://security.snyk.io/vuln/SNYK-PYTHON-ASTRBOT-14038276
- https://cve.imfht.com/detail/CVE-2026-7579
- https://github.com/AstrBotDevs/AstrBot/issues/2789
---

# AstrBot /api/auth/login 默认口令漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/7yW19OEBhKdwfbvwQCmOPRKwrFvoSa0S8yEW00X_sSeVOhcCUcGxaPvzWqXgfLgo0W3H1Or4fvCfVAEnRnvSPdizCfoG) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：默认口令
- **影响产品**：AstrBot
- **收录日期**：2025-08-22
- **PoC 状态**：Not yet public

## 描述

AstrBot 是一个松耦合、异步、支持多消息平台部署、具有易用的插件系统和完善的大语言模型（LLM）接入功能的聊天机器人及开发框架。AstrBot存在默认管理账户astrbot/astrbot。攻击者可通过默认口令漏洞控制整个平台，使用管理员权限操作核心的功能。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/AstrBotDevs/AstrBot/issues/8117
- https://www.sentinelone.com/vulnerability-database/cve-2026-7579/
- https://github.com/projectdiscovery/nuclei-templates/blob/main/http/default-logins/astrbot-default-login.yaml
- https://security.snyk.io/vuln/SNYK-PYTHON-ASTRBOT-14038276
- https://cve.imfht.com/detail/CVE-2026-7579
- https://github.com/AstrBotDevs/AstrBot/issues/2789
