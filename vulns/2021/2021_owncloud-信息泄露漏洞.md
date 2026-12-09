---
title: ownCloud 信息泄露漏洞
cve: ''
severity: 中危
type: 敏感信息泄露
vendor: owncloud
product: ownCloud
published: '2021-09-08'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/E2UaV6CPQPdzAPmT20Zn6r8ofy1Pw94PtKygneRbTZJ-Lt7ml7sZrNeUpXmbTJHk1269ZEr3
references:
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/webapp/ownCloud-graphapi-%E4%BF%A1%E6%81%AF%E6%B3%84%E9%9C%B2%E6%BC%8F%E6%B4%9E-CVE-2023-49103.md
- https://www.anquanke.com/post/id/291496
- https://stack.chaitin.com/vuldb/detail/d1671490-c09b-4f9f-aad3-e2d1e615c14f
- https://github.com/y1ong/blog-timeline/issues/317
- https://blog.csdn.net/m0_73896875/article/details/134663251
- https://www.tenablecloud.cn/plugins/nessus/189276
- https://www.aqtd.com/nd.jsp?id=5434
- https://avd.aliyun.com/detail?id=AVD-2013-0302
- https://www.cnvd.org.cn/patchInfo/show/100483
- https://www.greynoise.io/blog/cve-2023-49103-owncloud-critical-vulnerability-quickly-exploited-in-the-wild
- https://www.rapid7.com/blog/post/2023/12/01/etr-cve-2023-49103-critical-information-disclosure-in-owncloud-graph-api/
- https://threatprotect.qualys.com/2023/12/06/owncloud-sensitive-information-disclosure-vulnerability-cve-2023-49103/
- https://advisories.checkpoint.com/defense/advisories/public/2023/cpai-2023-1270.html/
- https://nvd.nist.gov/vuln/detail/cve-2023-49103
- https://owncloud.com/security-advisories/disclosure-of-sensitive-credentials-and-configuration-in-containerized-deployments/
- https://github.com/vulhub/vulhub/blob/master/owncloud/CVE-2023-49103/README.md
- https://www.sentinelone.com/vulnerability-database/cve-2023-49103/
---

# ownCloud 信息泄露漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/E2UaV6CPQPdzAPmT20Zn6r8ofy1Pw94PtKygneRbTZJ-Lt7ml7sZrNeUpXmbTJHk1269ZEr3) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：敏感信息泄露
- **影响产品**：ownCloud
- **收录日期**：2021-09-08
- **PoC 状态**：Not yet public

## 描述

Owncloud ownCloud是美国ownCloud（Owncloud）公司的一套个人云存储解决方案。 ownCloud Server 存在信息泄露漏洞，该漏洞源于生成的错误消息包含敏感信息。攻击者通过将某些字符附加到公共共享链接的查询参数，可能会触发错误，该错误将显示共享所有者的内部路径和用户名。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/webapp/ownCloud-graphapi-%E4%BF%A1%E6%81%AF%E6%B3%84%E9%9C%B2%E6%BC%8F%E6%B4%9E-CVE-2023-49103.md
- https://www.anquanke.com/post/id/291496
- https://stack.chaitin.com/vuldb/detail/d1671490-c09b-4f9f-aad3-e2d1e615c14f
- https://github.com/y1ong/blog-timeline/issues/317
- https://blog.csdn.net/m0_73896875/article/details/134663251
- https://www.tenablecloud.cn/plugins/nessus/189276
- https://www.aqtd.com/nd.jsp?id=5434
- https://avd.aliyun.com/detail?id=AVD-2013-0302
- https://www.cnvd.org.cn/patchInfo/show/100483
- https://www.greynoise.io/blog/cve-2023-49103-owncloud-critical-vulnerability-quickly-exploited-in-the-wild
- https://www.rapid7.com/blog/post/2023/12/01/etr-cve-2023-49103-critical-information-disclosure-in-owncloud-graph-api/
- https://threatprotect.qualys.com/2023/12/06/owncloud-sensitive-information-disclosure-vulnerability-cve-2023-49103/
- https://advisories.checkpoint.com/defense/advisories/public/2023/cpai-2023-1270.html/
- https://nvd.nist.gov/vuln/detail/cve-2023-49103
- https://owncloud.com/security-advisories/disclosure-of-sensitive-credentials-and-configuration-in-containerized-deployments/
- https://github.com/vulhub/vulhub/blob/master/owncloud/CVE-2023-49103/README.md
- https://www.sentinelone.com/vulnerability-database/cve-2023-49103/
