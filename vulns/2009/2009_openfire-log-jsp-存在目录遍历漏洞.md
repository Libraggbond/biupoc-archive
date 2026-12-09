---
title: Openfire /log.jsp 存在目录遍历漏洞
cve: ''
severity: 低危
type: 路径遍历
vendor: igniterealtime
product: Openfire
published: '2009-02-10'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/JXkVqpjSTZWDBMVC6WYDxeh3EEQiRnidufXYSeFj4oaucn49Vv-IUHPO1-qOPKrO45neU0HoIyAgbcpnpAIA6NCYZt4P
references:
- https://0xf4n9x.github.io/cve-2023-32315-openfire-auth-bypass.html
- https://cve.imfht.com/detail/CVE-2009-0497
- https://exchange.xforce.ibmcloud.com/vulnerabilities/47806
- https://discourse.igniterealtime.org/t/openfire-security-vulnerabilities/52478
- https://github.com/igniterealtime/Openfire/security/advisories/GHSA-gw42-f939-fhvm
- https://nvd.nist.gov/vuln/detail/cve-2023-32315
- https://www.wangsu.com/news/content/blog/3614
- https://www.aqtd.com/nd.jsp?id=4263
- https://vsociety.medium.com/cve-2023-32315-path-traversal-in-openfire-leads-to-rce-10f988e06236
- https://www.tenablecloud.cn/plugins/was/114197
- https://vulners.com/seebug/SSV:4644
- https://www.nsfocus.net/vulndb/12825
---

# Openfire /log.jsp 存在目录遍历漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/JXkVqpjSTZWDBMVC6WYDxeh3EEQiRnidufXYSeFj4oaucn49Vv-IUHPO1-qOPKrO45neU0HoIyAgbcpnpAIA6NCYZt4P) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：低危
- **漏洞类型**：路径遍历
- **影响产品**：Openfire
- **收录日期**：2009-02-10
- **PoC 状态**：Not yet public

## 描述

Openfire是一款开放源码的实时协同程序 。 Ignite Realtime Openfire 3.6.2版本中的log.jsp存在目录遍历漏洞。远程攻击者可以借助log参数中的"../"，读取任意文件。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://0xf4n9x.github.io/cve-2023-32315-openfire-auth-bypass.html
- https://cve.imfht.com/detail/CVE-2009-0497
- https://exchange.xforce.ibmcloud.com/vulnerabilities/47806
- https://discourse.igniterealtime.org/t/openfire-security-vulnerabilities/52478
- https://github.com/igniterealtime/Openfire/security/advisories/GHSA-gw42-f939-fhvm
- https://nvd.nist.gov/vuln/detail/cve-2023-32315
- https://www.wangsu.com/news/content/blog/3614
- https://www.aqtd.com/nd.jsp?id=4263
- https://vsociety.medium.com/cve-2023-32315-path-traversal-in-openfire-leads-to-rce-10f988e06236
- https://www.tenablecloud.cn/plugins/was/114197
- https://vulners.com/seebug/SSV:4644
- https://www.nsfocus.net/vulndb/12825
