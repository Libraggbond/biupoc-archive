---
title: Discourse 资源管理错误漏洞
cve: ''
severity: 中危
type: 其他
vendor: discourse
product: Discourse
published: '2025-02-06'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/RuikNitOegaOIiD5Fi9FHV-DU5UoTTukEXP-rjnAREwBrNiuua_gKkpxbSTazg5PUlQRvPtf0hiVg-4p1Q
references:
- https://vulners.com/cnnvd/CNNVD-202410-601
- https://stack.chaitin.com/vuldb/detail/62c96fdb-2bd0-485b-a9e1-1c3d7c05900e
- https://cve.imfht.com/detail/CVE-2023-28440
- https://www.nsfocus.net/vulndb/94327
- https://cve.imfht.com/detail/CVE-2024-21655
- https://security.zone.ci/aliyun/ali_nvd/25264.html
- https://www.cnvd.org.cn/flaw/show/CNVD-2024-14089
- https://cve.imfht.com/detail/CVE-2023-36818
- https://vulners.com/cve/CVE-2023-28440
- https://nvd.nist.gov/vuln/detail/CVE-2024-43789
---

# Discourse 资源管理错误漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/RuikNitOegaOIiD5Fi9FHV-DU5UoTTukEXP-rjnAREwBrNiuua_gKkpxbSTazg5PUlQRvPtf0hiVg-4p1Q) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：其他
- **影响产品**：Discourse
- **收录日期**：2025-02-06
- **PoC 状态**：Not yet public

## 描述

Discourse是Discourse开源的一套开源的社区讨论平台。该平台包括社区、电子邮件和聊天室等功能。 Discourse存在资源管理错误漏洞，该漏洞源于生成内联onebox的URL端点没有限制接受的URL数量，导致恶意用户可以造成拒绝服务攻击。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://vulners.com/cnnvd/CNNVD-202410-601
- https://stack.chaitin.com/vuldb/detail/62c96fdb-2bd0-485b-a9e1-1c3d7c05900e
- https://cve.imfht.com/detail/CVE-2023-28440
- https://www.nsfocus.net/vulndb/94327
- https://cve.imfht.com/detail/CVE-2024-21655
- https://security.zone.ci/aliyun/ali_nvd/25264.html
- https://www.cnvd.org.cn/flaw/show/CNVD-2024-14089
- https://cve.imfht.com/detail/CVE-2023-36818
- https://vulners.com/cve/CVE-2023-28440
- https://nvd.nist.gov/vuln/detail/CVE-2024-43789
