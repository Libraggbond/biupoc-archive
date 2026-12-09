---
title: Atlassian Confluence Server和Data Center远程代码执行漏洞
cve: ''
severity: 高危
type: Code-execution
vendor: atlassian
product: Confluence Server和Data Center
published: '2024-02-22'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Be-qyQCUhz4EL2uiAM_NcWM6WpS9TxlDZldAguz2I0-xF_0UaKGvrLZtSdQQGqFB_Kei_MSRQBOy8gopVLJHncYryTd6LHhn3tFOx4E4Kky7AMPvcEd263PPYKI
references:
- https://confluence.atlassian.com/security/cve-2023-22527-rce-remote-code-execution-vulnerability-in-confluence-data-center-and-confluence-server-1333990257.html
- https://jira.atlassian.com/browse/CONFSERVER-88265
- https://its.ny.gov/2024-006
- https://confluence.atlassian.com/security/cve-2023-22518-improper-authorization-vulnerability-in-confluence-data-center-and-server-1311473907.html
- https://www.sentinelone.com/vulnerability-database/cve-2021-26084/
- https://www.cyber.gov.au/about-us/view-all-content/alerts-and-advisories/remote-code-execution-vulnerability-confluence-data-center-and-confluence-server
- https://blackkite.com/reports/atlassian-confluence-rce-vulnerability-may-create-the-next-third-party-data-breach-wave
- https://www.acunetix.com/vulnerabilities/web/unauthenticated-remote-code-execution-vulnerability-in-confluence-server-and-data-center/
- https://github.com/MaanVader/CVE-2023-22527-POC
- https://ccb.belgium.be/advisories/warning-active-exploitation-critical-remote-code-execution-outdated-atlassian-confluence
- https://jira.atlassian.com/browse/CONFSERVER-95832
- https://jira.atlassian.com/browse/CONFSERVER-99215
- https://app.opencve.io/cve/?vendor=atlassian
- https://www.sonicwall.com/blog/confluence-data-center-and-server-remote-code-execution-vulnerability
- https://www.rapid7.com/blog/post/2022/06/02/active-exploitation-of-confluence-cve-2022-26134/
- https://www.exploit-db.com/exploits/51904
- https://www.atlassian.com/trust/security/advisories
- https://www.trendmicro.com/en_us/research/24/b/unveiling-atlassian-confluence-vulnerability-cve-2023-22527--und.html
- https://www.offsec.com/blog/cve-2024-21683/
- https://projectdiscovery.io/blog/atlassian-confluence-ssti-remote-code-execution
---

# Atlassian Confluence Server和Data Center远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Be-qyQCUhz4EL2uiAM_NcWM6WpS9TxlDZldAguz2I0-xF_0UaKGvrLZtSdQQGqFB_Kei_MSRQBOy8gopVLJHncYryTd6LHhn3tFOx4E4Kky7AMPvcEd263PPYKI) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：Code-execution
- **影响产品**：Confluence Server和Data Center
- **收录日期**：2024-02-22
- **PoC 状态**：Not yet public

## 描述

Atlassian Confluenc服务器和数据中心存在远程代码执行漏洞，此漏洞是由于软件未对输入进行过滤导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://confluence.atlassian.com/security/cve-2023-22527-rce-remote-code-execution-vulnerability-in-confluence-data-center-and-confluence-server-1333990257.html
- https://jira.atlassian.com/browse/CONFSERVER-88265
- https://its.ny.gov/2024-006
- https://confluence.atlassian.com/security/cve-2023-22518-improper-authorization-vulnerability-in-confluence-data-center-and-server-1311473907.html
- https://www.sentinelone.com/vulnerability-database/cve-2021-26084/
- https://www.cyber.gov.au/about-us/view-all-content/alerts-and-advisories/remote-code-execution-vulnerability-confluence-data-center-and-confluence-server
- https://blackkite.com/reports/atlassian-confluence-rce-vulnerability-may-create-the-next-third-party-data-breach-wave
- https://www.acunetix.com/vulnerabilities/web/unauthenticated-remote-code-execution-vulnerability-in-confluence-server-and-data-center/
- https://github.com/MaanVader/CVE-2023-22527-POC
- https://ccb.belgium.be/advisories/warning-active-exploitation-critical-remote-code-execution-outdated-atlassian-confluence
- https://jira.atlassian.com/browse/CONFSERVER-95832
- https://jira.atlassian.com/browse/CONFSERVER-99215
- https://app.opencve.io/cve/?vendor=atlassian
- https://www.sonicwall.com/blog/confluence-data-center-and-server-remote-code-execution-vulnerability
- https://www.rapid7.com/blog/post/2022/06/02/active-exploitation-of-confluence-cve-2022-26134/
- https://www.exploit-db.com/exploits/51904
- https://www.atlassian.com/trust/security/advisories
- https://www.trendmicro.com/en_us/research/24/b/unveiling-atlassian-confluence-vulnerability-cve-2023-22527--und.html
- https://www.offsec.com/blog/cve-2024-21683/
- https://projectdiscovery.io/blog/atlassian-confluence-ssti-remote-code-execution
