---
title: 用友NC doSingUp SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 用友
product: 用友NC
published: '2025-08-25'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/T45u61qWba3xouUlfA0Ing8xoUsjMO0y9wpcHzbYbZQzYDLUQcOfDQxYvYRjNHnuNfKWVMLkH5EDKg
references:
- https://mrxn.net/jswz/yonyou-nc-ActivityNotice-doSingUp-sqli.html
- https://cn-sec.com/archives/5065409.html
- https://security.zone.ci/secarticles/wx/511012.html
- https://bdziyi.com/66162/
- https://www.gm7.org/archives/48857
- https://ddpoc.com/DVB-2025-10017.html
- https://mrxn.net/tag/%E7%94%A8%E5%8F%8B
- https://cn-sec.com/archives/tag/%E7%94%A8%E5%8F%8Bnc
---

# 用友NC doSingUp SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/T45u61qWba3xouUlfA0Ing8xoUsjMO0y9wpcHzbYbZQzYDLUQcOfDQxYvYRjNHnuNfKWVMLkH5EDKg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：用友NC
- **收录日期**：2025-08-25
- **PoC 状态**：Not yet public

## 描述

用友NC系统的doSingUp 接口存在SQL注入漏洞。攻击者可通过构造恶意的 SQL语句注入请求参数，绕过身份验证或获取数据库敏感信息，进而可能导致任意数据读取等操作

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/yonyou-nc-ActivityNotice-doSingUp-sqli.html
- https://cn-sec.com/archives/5065409.html
- https://security.zone.ci/secarticles/wx/511012.html
- https://bdziyi.com/66162/
- https://www.gm7.org/archives/48857
- https://ddpoc.com/DVB-2025-10017.html
- https://mrxn.net/tag/%E7%94%A8%E5%8F%8B
- https://cn-sec.com/archives/tag/%E7%94%A8%E5%8F%8Bnc
