---
title: Dataease H2 JDBC 远程代码执行漏洞
cve: ''
severity: 严重
type: 远程代码执行
vendor: dataease
product: Dataease H2 JDBC
published: '2025-08-26 10:42:53'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Nyl1fXGI_eBuDsqxCHkzEIGzs1XjHxrkRM2yXhQfSh6kmrzrd8wsRiF1iqR1QYMADjBilRi-dH-ZcSrMLZz3fFeqJVI
references:
- https://github.com/dataease/dataease/security/advisories/GHSA-h7hj-4j78-cvc7
- https://www.cnblogs.com/cwkiller/p/18957721
- https://www.sentinelone.com/vulnerability-database/cve-2025-62420/
- https://github.com/dataease/dataease/security/advisories/GHSA-v37q-vh67-9rqv
- https://cn-sec.com/archives/3997362.html
- https://nvd.nist.gov/vuln/detail/CVE-2025-57772
- https://www.sentinelone.com/vulnerability-database/cve-2025-58748/
- https://github.com/dataease/dataease/security/advisories/GHSA-x97w-69ff-r55q
- https://www.cnblogs.com/cwkiller/p/18957726
- https://avd.aliyun.com/product?prod=dataease
---

# Dataease H2 JDBC 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Nyl1fXGI_eBuDsqxCHkzEIGzs1XjHxrkRM2yXhQfSh6kmrzrd8wsRiF1iqR1QYMADjBilRi-dH-ZcSrMLZz3fFeqJVI) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：Dataease H2 JDBC
- **收录日期**：2025-08-26 10:42:53
- **PoC 状态**：Not yet public

## 描述

远程代码执行漏洞是指攻击者通过某些漏洞在服务器上执行任意代码，这通常是由于应用程序对外部输入的验证不足或处理不当造成的。攻击者可以利用这个漏洞上传恶意代码或直接通过HTTP请求发送恶意代码，从而控制服务器，进行包括数据窃取、网站篡改、服务器资源滥用等在内的多种恶意行为。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/dataease/dataease/security/advisories/GHSA-h7hj-4j78-cvc7
- https://www.cnblogs.com/cwkiller/p/18957721
- https://www.sentinelone.com/vulnerability-database/cve-2025-62420/
- https://github.com/dataease/dataease/security/advisories/GHSA-v37q-vh67-9rqv
- https://cn-sec.com/archives/3997362.html
- https://nvd.nist.gov/vuln/detail/CVE-2025-57772
- https://www.sentinelone.com/vulnerability-database/cve-2025-58748/
- https://github.com/dataease/dataease/security/advisories/GHSA-x97w-69ff-r55q
- https://www.cnblogs.com/cwkiller/p/18957726
- https://avd.aliyun.com/product?prod=dataease
