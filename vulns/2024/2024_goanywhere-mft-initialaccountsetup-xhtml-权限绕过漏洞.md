---
title: GoAnywhere MFT InitialAccountSetup.xhtml 权限绕过漏洞
cve: ''
severity: 严重
type: 鉴权绕过
vendor: ''
product: GoAnywhere MFT
published: '2024-01-24'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/c1OX1zITDp-UAyZIbKgNkYhB7DQoaHtz1VfdXDOVo_IszKxvb15BO-6XhwVx5YpZJK-YCU5PNASKQp3cQkxuZRQf01gd5zA5r3WPo3fo9OF2bWuFqRc
references:
- https://www.fortra.com/security/advisories/product-security/fi-2024-001
- https://www.rapid7.com/blog/post/2024/01/23/etr-cve-2024-0204-critical-authentication-bypass-in-fortra-goanywhere-mft/
- https://horizon3.ai/attack-research/attack-blogs/cve-2024-0204-fortra-goanywhere-mft-authentication-bypass-deep-dive/
- https://www.secrss.com/articles/63199
- https://cloud.tencent.com/developer/article/2385578
- https://www.venustech.com.cn/new_type/aqtg/20240129/26954.html
- https://zhi.oscs1024.com/40891.html
- https://cn-sec.com/archives/2426832.html
- https://www.kroll.com/en/publications/cyber/authentication-bypass-in-fortra-goanywhere-mft
- https://github.com/horizon3ai/CVE-2024-0204
- https://www.exploit-db.com/exploits/52308
- https://nvd.nist.gov/vuln/detail/CVE-2024-0204
---

# GoAnywhere MFT InitialAccountSetup.xhtml 权限绕过漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/c1OX1zITDp-UAyZIbKgNkYhB7DQoaHtz1VfdXDOVo_IszKxvb15BO-6XhwVx5YpZJK-YCU5PNASKQp3cQkxuZRQf01gd5zA5r3WPo3fo9OF2bWuFqRc) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：鉴权绕过
- **影响产品**：GoAnywhere MFT
- **收录日期**：2024-01-24
- **PoC 状态**：Not yet public

## 描述

Fortra GoAnywhere MFT是美国Fortra公司的一种安全的文件传输解决方案。 Fortra GoAnywhere MFT 7.4.1之前版本存在安全漏洞。攻击者利用该漏洞绕过身份验证，从而通过管理门户创建管理员用户。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.fortra.com/security/advisories/product-security/fi-2024-001
- https://www.rapid7.com/blog/post/2024/01/23/etr-cve-2024-0204-critical-authentication-bypass-in-fortra-goanywhere-mft/
- https://horizon3.ai/attack-research/attack-blogs/cve-2024-0204-fortra-goanywhere-mft-authentication-bypass-deep-dive/
- https://www.secrss.com/articles/63199
- https://cloud.tencent.com/developer/article/2385578
- https://www.venustech.com.cn/new_type/aqtg/20240129/26954.html
- https://zhi.oscs1024.com/40891.html
- https://cn-sec.com/archives/2426832.html
- https://www.kroll.com/en/publications/cyber/authentication-bypass-in-fortra-goanywhere-mft
- https://github.com/horizon3ai/CVE-2024-0204
- https://www.exploit-db.com/exploits/52308
- https://nvd.nist.gov/vuln/detail/CVE-2024-0204
