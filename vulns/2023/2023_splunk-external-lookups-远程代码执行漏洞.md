---
title: Splunk External Lookups 远程代码执行漏洞
cve: ''
severity: 高危
type: 未授权访问
vendor: splunk
product: Splunk
published: '2023-08-31'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/uR8tDBufZH_S6LNLZFPyXUxOtp3wHd48BdOfRQ_-FzvFVbI4oGOAIboEw2Xu0829CVLCb25kL3IEJdtXtRBZ0pWRVj4gXMhVJnOP
references:
- https://advisory.splunk.com/advisories/SVD-2024-0705
- https://nvd.nist.gov/vuln/detail/CVE-2024-36985
- https://avd.aliyun.com/detail?id=AVD-2023-40598
- https://www.sentinelone.com/vulnerability-database/cve-2024-36985/
- https://securityaffairs.com/165204/security/splunk-enterprise-and-cloud-platform-flaws.html
- https://gbhackers.com/splunk-enterprise-vulnerabilities/
- https://www.invicti.com/blog/web-security/splunk-enterprise-affected-by-cve-2023-40598
- https://advisory.splunk.com/advisories/SVD-2023-1104
---

# Splunk External Lookups 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/uR8tDBufZH_S6LNLZFPyXUxOtp3wHd48BdOfRQ_-FzvFVbI4oGOAIboEw2Xu0829CVLCb25kL3IEJdtXtRBZ0pWRVj4gXMhVJnOP) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：未授权访问
- **影响产品**：Splunk
- **收录日期**：2023-08-31
- **PoC 状态**：Not yet public

## 描述

Splunk 是一款顶级的日志分析软件。2023年8月，官方发布安全更新，披露其存在后台远程代码执行漏洞，攻击者可利用 External Lookups 构造恶意请求执行任意代码控制服务器。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://advisory.splunk.com/advisories/SVD-2024-0705
- https://nvd.nist.gov/vuln/detail/CVE-2024-36985
- https://avd.aliyun.com/detail?id=AVD-2023-40598
- https://www.sentinelone.com/vulnerability-database/cve-2024-36985/
- https://securityaffairs.com/165204/security/splunk-enterprise-and-cloud-platform-flaws.html
- https://gbhackers.com/splunk-enterprise-vulnerabilities/
- https://www.invicti.com/blog/web-security/splunk-enterprise-affected-by-cve-2023-40598
- https://advisory.splunk.com/advisories/SVD-2023-1104
