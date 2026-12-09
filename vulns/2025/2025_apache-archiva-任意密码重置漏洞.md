---
title: Apache Archiva 任意密码重置漏洞
cve: ''
severity: 高危
type: 未授权访问
vendor: apache
product: Apache Archiva
published: '2025-01-09'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/0Z2ZhODYerTUmAM3OEnD52TaS6xRB8LllxzGcN0D5jmIWdZcjIAf_UzxDQo6mQqMrovC8UyQ88wirS6k9w8-z750
references:
- https://zhuanlan.zhihu.com/p/555165686
- https://blog.csdn.net/LJQClqjc/article/details/126363415
- https://www.secevery.com/toBugInfo?id=1877292953661915138
- http://www.chuanpuyun.com/article/8066.html
- https://nvd.nist.gov/vuln/detail/CVE-2022-29405
- https://archiva.apache.org/security.html
- https://cve.imfht.com/detail/CVE-2022-29405?lang=en
- https://github.com/advisories/GHSA-5hqc-x78w-3cmw
- https://vuldb.com/vuln/200682
- https://archiva.apache.org/docs/2.2.8/release-notes.html
---

# Apache Archiva 任意密码重置漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/0Z2ZhODYerTUmAM3OEnD52TaS6xRB8LllxzGcN0D5jmIWdZcjIAf_UzxDQo6mQqMrovC8UyQ88wirS6k9w8-z750) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：未授权访问
- **影响产品**：Apache Archiva
- **收录日期**：2025-01-09
- **PoC 状态**：Not yet public

## 描述

Apache Archiva 在创建重置密码密钥时未对当前用户进行校验，导致未登录的用户可创建重置密码的密钥，而后重置任意用户的密码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://zhuanlan.zhihu.com/p/555165686
- https://blog.csdn.net/LJQClqjc/article/details/126363415
- https://www.secevery.com/toBugInfo?id=1877292953661915138
- http://www.chuanpuyun.com/article/8066.html
- https://nvd.nist.gov/vuln/detail/CVE-2022-29405
- https://archiva.apache.org/security.html
- https://cve.imfht.com/detail/CVE-2022-29405?lang=en
- https://github.com/advisories/GHSA-5hqc-x78w-3cmw
- https://vuldb.com/vuln/200682
- https://archiva.apache.org/docs/2.2.8/release-notes.html
