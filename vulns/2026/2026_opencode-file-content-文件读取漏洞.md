---
title: OpenCode /file/content 文件读取漏洞
cve: ''
severity: 高危
type: 文件读取,热点
vendor: opencode
product: OpenCode
published: '2026-04-29'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/DBA1G5RxgUdf8MGBQiYX8IbSGT0WfN3rhcrlBaOus-FISVfpmueZQX4VJh25dbJXqYVDppiAax7DY-9LFPduEHNJhJw
references:
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/ai/OpenCode-%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E-CVE-2026-22812.md
- https://www.bx33661.com/blog/opencode-vulnerability-analysis/
- https://github.com/anomalyco/opencode/issues/6355
- https://cy.md/opencode-rce/
- https://github.com/0xgh057r3c0n/CVE-2026-22812
- https://github.com/advisories/GHSA-vxw4-wv6m-9hhh
- https://nvd.nist.gov/vuln/detail/CVE-2026-22812
- https://github.com/anomalyco/opencode/security/advisories/GHSA-vxw4-wv6m-9hhh
- https://byteiota.com/opencode-rce-cvss-10-vulnerability/
- https://www.thehackerwire.com/opencode-agent-rce-via-unauthenticated-local-server/
---

# OpenCode /file/content 文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/DBA1G5RxgUdf8MGBQiYX8IbSGT0WfN3rhcrlBaOus-FISVfpmueZQX4VJh25dbJXqYVDppiAax7DY-9LFPduEHNJhJw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件读取,热点
- **影响产品**：OpenCode
- **收录日期**：2026-04-29
- **PoC 状态**：Not yet public

## 描述

OpenCode 是一款在线代码编辑器和协作平台，为开发者提供代码编写、调试、分享等功能。OpenCode /file/content 接口存在文件读取漏洞，攻击者可通过构造恶意 path 参数进行目录穿越，读取服务器上任意文件，可能导致源代码泄露、配置信息泄露等安全风险。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/ai/OpenCode-%E8%BF%9C%E7%A8%8B%E4%BB%A3%E7%A0%81%E6%89%A7%E8%A1%8C%E6%BC%8F%E6%B4%9E-CVE-2026-22812.md
- https://www.bx33661.com/blog/opencode-vulnerability-analysis/
- https://github.com/anomalyco/opencode/issues/6355
- https://cy.md/opencode-rce/
- https://github.com/0xgh057r3c0n/CVE-2026-22812
- https://github.com/advisories/GHSA-vxw4-wv6m-9hhh
- https://nvd.nist.gov/vuln/detail/CVE-2026-22812
- https://github.com/anomalyco/opencode/security/advisories/GHSA-vxw4-wv6m-9hhh
- https://byteiota.com/opencode-rce-cvss-10-vulnerability/
- https://www.thehackerwire.com/opencode-agent-rce-via-unauthenticated-local-server/
