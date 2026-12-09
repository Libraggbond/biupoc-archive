---
title: DeepSeek Harness HOST 权限绕过漏洞
cve: ''
severity: 高危
type: 权限绕过
vendor: ''
product: ''
published: '2026-08-31'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/ZnV03E8LrX6lRGav_wTIdg1pd91YAJSb4A9vs39iEpUgGf2AMGkZ2vCcA1PDlipp1-xubY0mhHYpaTcU3EQwb4DsyA
references:
- https://gobysec.net/updates#
---

# DeepSeek Harness HOST 权限绕过漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ZnV03E8LrX6lRGav_wTIdg1pd91YAJSb4A9vs39iEpUgGf2AMGkZ2vCcA1PDlipp1-xubY0mhHYpaTcU3EQwb4DsyA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：权限绕过
- **收录日期**：2026-08-31
- **PoC 状态**：Not yet public

## 描述

DeepSeek Harness 是深度求索推出的 AI 编程助手桌面端应用，提供代码生成、调试、问答等功能。该应用的高权限 RPC 接口通过 Host 头校验限制访问来源，攻击者通过伪造 Host 头为 localhost 即可绕过该限制，未授权访问 /api/settings.mutate 接口，进而可操控 AI Agent 执行任意命令。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#
