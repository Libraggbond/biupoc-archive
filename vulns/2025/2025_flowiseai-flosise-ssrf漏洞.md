---
title: FlowiseAI/Flosise SSRF漏洞
cve: ''
severity: 中危
type: SSRF
vendor: ''
product: FlowiseAI Flosise
published: '2025-09-17'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/z_p26F9_crvDG3NNFifixFsi76xJsXe3d4oeVBS-57mdhNm941X_OZzxHX6lh28snm1V
references:
- https://github.com/FlowiseAI/Flowise/security/advisories/GHSA-hr92-4q35-4j3m
- https://security.snyk.io/vuln/SNYK-JS-FLOWISE-16111571
- https://nvd.nist.gov/vuln/detail/CVE-2026-31829
- https://github.com/FlowiseAI/Flowise/security/advisories/GHSA-fvcw-9w9r-pxc7
- https://ddpoc.com/DVB-2025-10218.html
- https://github.com/FlowiseAI/Flowise/security/advisories/GHSA-9hrv-gvrv-6gf2
- https://security.snyk.io/vuln/SNYK-JS-FLOWISECOMPONENTS-16115515
- https://github.com/FlowiseAI/Flowise/security/advisories/GHSA-6r77-hqx7-7vw8
- https://cve.imfht.com/vendor/FlowiseAI?lang=en
---

# FlowiseAI/Flosise SSRF漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/z_p26F9_crvDG3NNFifixFsi76xJsXe3d4oeVBS-57mdhNm941X_OZzxHX6lh28snm1V) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：SSRF
- **影响产品**：FlowiseAI Flosise
- **收录日期**：2025-09-17
- **PoC 状态**：Not yet public

## 描述

在 Flowise 应用程序中存在ssrf漏洞，允许攻击者使用 Flowise 服务器作为代理来访问内部网络 Web 服务并探索其链接结构

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/FlowiseAI/Flowise/security/advisories/GHSA-hr92-4q35-4j3m
- https://security.snyk.io/vuln/SNYK-JS-FLOWISE-16111571
- https://nvd.nist.gov/vuln/detail/CVE-2026-31829
- https://github.com/FlowiseAI/Flowise/security/advisories/GHSA-fvcw-9w9r-pxc7
- https://ddpoc.com/DVB-2025-10218.html
- https://github.com/FlowiseAI/Flowise/security/advisories/GHSA-9hrv-gvrv-6gf2
- https://security.snyk.io/vuln/SNYK-JS-FLOWISECOMPONENTS-16115515
- https://github.com/FlowiseAI/Flowise/security/advisories/GHSA-6r77-hqx7-7vw8
- https://cve.imfht.com/vendor/FlowiseAI?lang=en
