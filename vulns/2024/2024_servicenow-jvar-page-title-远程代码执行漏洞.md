---
title: ServiceNow jvar_page_title 远程代码执行漏洞
cve: ''
severity: 高危
type: 远程代码执行
vendor: servicenow
product: ServiceNow
published: '2024-07-12'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/CN03YX7HCnf1uP5fcOT-bKDA4eabI_KHJQK4EbQjh6QmFXsbqu1D1_LYxMxTxPGMg3_UxvsF5SagrSnzSEdS2Sa1hHK9-VDr8MlzSMpc
references:
- https://www.assetnote.io/resources/research/chaining-three-bugs-to-access-all-your-servicenow-data/
- https://www.cyfirma.com/research/servicenow-rce-cve-2024-4879-vulnerability-analysis-and-exploitation/
- https://www.resecurity.com/blog/article/cve-2024-4879-and-cve-2024-5217-servicenow-rce-exploitation-in-a-global-reconnaissance-campaign
- https://nvd.nist.gov/vuln/detail/CVE-2024-4879
- https://support.servicenow.com/kb?id=kb_article_view&sysparm_article=KB1644293
- https://www.traceable.ai/blog-post/service-now-rce---the-three-keys-to-servicenows-data-vault
- https://www.deepwatch.com/labs/attackers-exploit-chain-of-vulnerabilities-in-servicenow-to-dump-user-list/
- https://juejin.cn/post/7639210162742853672
- https://www.resilientx.com/blog/cve-2024-5217-servicenow-vulnerability
- https://fortiguard.fortinet.com/cn/outbreak-alert/servicenow-rce
---

# ServiceNow jvar_page_title 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/CN03YX7HCnf1uP5fcOT-bKDA4eabI_KHJQK4EbQjh6QmFXsbqu1D1_LYxMxTxPGMg3_UxvsF5SagrSnzSEdS2Sa1hHK9-VDr8MlzSMpc) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：远程代码执行
- **影响产品**：ServiceNow
- **收录日期**：2024-07-12
- **PoC 状态**：Not yet public

## 描述

ServiceNow是美国ServiceNow公司的一个云计算平台。以帮助公司管理企业运营的数字工作流程。 ServiceNow存在安全漏洞。攻击者利用该漏洞可以在 Now Platform 的环境中远程执行代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.assetnote.io/resources/research/chaining-three-bugs-to-access-all-your-servicenow-data/
- https://www.cyfirma.com/research/servicenow-rce-cve-2024-4879-vulnerability-analysis-and-exploitation/
- https://www.resecurity.com/blog/article/cve-2024-4879-and-cve-2024-5217-servicenow-rce-exploitation-in-a-global-reconnaissance-campaign
- https://nvd.nist.gov/vuln/detail/CVE-2024-4879
- https://support.servicenow.com/kb?id=kb_article_view&sysparm_article=KB1644293
- https://www.traceable.ai/blog-post/service-now-rce---the-three-keys-to-servicenows-data-vault
- https://www.deepwatch.com/labs/attackers-exploit-chain-of-vulnerabilities-in-servicenow-to-dump-user-list/
- https://juejin.cn/post/7639210162742853672
- https://www.resilientx.com/blog/cve-2024-5217-servicenow-vulnerability
- https://fortiguard.fortinet.com/cn/outbreak-alert/servicenow-rce
