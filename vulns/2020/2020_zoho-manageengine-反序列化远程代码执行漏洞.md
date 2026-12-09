---
title: Zoho ManageEngine 反序列化远程代码执行漏洞
cve: ''
severity: 严重
type: 逻辑漏洞
vendor: ''
product: Gin
published: '2020-03-07'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/rOSw3tag7WXFgElV3WLGO8hJbnqsCjed4N2NsDN3jpzNucDCzY-RzYxRxo-n13BB9PUq5GOdYdbS1jifWHbeiVD-kvjEv6HU9xl9wobcABVn
references:
- https://nvd.nist.gov/vuln/detail/CVE-2020-10189
- https://www.anquanke.com/post/id/200474
- https://y4er.com/posts/cve-2020-10189-zoho-manageengine-rce/
- https://www.manageengine.com/products/desktop-central/remote-code-execution-vulnerability.html
- https://www.sentinelone.com/vulnerability-database/cve-2020-10189/
- https://srcincite.io/advisories/src-2020-0011/
- https://www.exploit-db.com/exploits/48224
- https://blog.reconinfosec.com/analysis-of-exploitation-cve-2020-10189
- https://securityaffairs.com/132797/hacking/zoho-manageengine-adaudit-plus-rce.html
- https://horizon3.ai/attack-research/disclosures/red-team-blog-cve-2022-28219/
---

# Zoho ManageEngine 反序列化远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/rOSw3tag7WXFgElV3WLGO8hJbnqsCjed4N2NsDN3jpzNucDCzY-RzYxRxo-n13BB9PUq5GOdYdbS1jifWHbeiVD-kvjEv6HU9xl9wobcABVn) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：逻辑漏洞
- **影响产品**：Gin
- **收录日期**：2020-03-07
- **PoC 状态**：Not yet public

## 描述

Zoho ManageEngine Desktop Central 10.0.474之前的版本允许远程代码执行，因为FileStorage类中getChartImage中不受信任的数据被反序列化。这与CewolfServlet和MDMLogUploaderServlet servlet相关。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2020-10189
- https://www.anquanke.com/post/id/200474
- https://y4er.com/posts/cve-2020-10189-zoho-manageengine-rce/
- https://www.manageengine.com/products/desktop-central/remote-code-execution-vulnerability.html
- https://www.sentinelone.com/vulnerability-database/cve-2020-10189/
- https://srcincite.io/advisories/src-2020-0011/
- https://www.exploit-db.com/exploits/48224
- https://blog.reconinfosec.com/analysis-of-exploitation-cve-2020-10189
- https://securityaffairs.com/132797/hacking/zoho-manageengine-adaudit-plus-rce.html
- https://horizon3.ai/attack-research/disclosures/red-team-blog-cve-2022-28219/
