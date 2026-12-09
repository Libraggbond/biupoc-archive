---
title: Polycom视频会议系统 importDBFromMaster 远程命令执行漏洞
cve: ''
severity: 严重
type: 远程命令执行
vendor: ''
product: OM视频会议系统
published: '2024-12-09 16:41:00'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/U68yNOdFBtcrSQ7q-SrfQ-fD_WqRQBXlzqyyDLVS4RfkoxSAJu7owGN5XUiINxHZ9LGUSvdjMP-eWAhmKquYvSYjroE8g6Mvj43JzbvauCHVYw-FUo0BNDcvWYZcGsVK
references:
- https://www.secevery.com/toBugInfo?id=1866043831424434178
- https://www.anquanke.com/post/id/87241
- https://www.4hou.com/posts/GvXK
- https://staaldraad.github.io/2017/11/12/polycom-hdx-rce/
- https://nvd.nist.gov/vuln/detail/CVE-2025-34093
- https://sec-consult.com/vulnerability-lab/advisory/authenticated-command-injection-in-poly-studio/
- https://vulncheck.com/advisories/polycom-hdx-series-telnet-rce
- https://www.exploit-db.com/exploits/37449
---

# Polycom视频会议系统 importDBFromMaster 远程命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/U68yNOdFBtcrSQ7q-SrfQ-fD_WqRQBXlzqyyDLVS4RfkoxSAJu7owGN5XUiINxHZ9LGUSvdjMP-eWAhmKquYvSYjroE8g6Mvj43JzbvauCHVYw-FUo0BNDcvWYZcGsVK) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程命令执行
- **影响产品**：OM视频会议系统
- **收录日期**：2024-12-09 16:41:00
- **PoC 状态**：Not yet public

## 描述

远程命令执行漏洞是指攻击者通过构造特定的请求，使得服务器端执行非预期的命令，从而可能导致未授权的数据访问、权限提升、服务中断等严重后果。这种漏洞通常由于应用程序对用户输入的验证不充分或者对外部命令调用缺乏必要的安全控制而产生。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.secevery.com/toBugInfo?id=1866043831424434178
- https://www.anquanke.com/post/id/87241
- https://www.4hou.com/posts/GvXK
- https://staaldraad.github.io/2017/11/12/polycom-hdx-rce/
- https://nvd.nist.gov/vuln/detail/CVE-2025-34093
- https://sec-consult.com/vulnerability-lab/advisory/authenticated-command-injection-in-poly-studio/
- https://vulncheck.com/advisories/polycom-hdx-series-telnet-rce
- https://www.exploit-db.com/exploits/37449
