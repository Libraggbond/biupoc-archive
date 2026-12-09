---
title: 泛微E-cology10 /papi/passport/appnew/login/appLogin 未授权访问漏洞
cve: ''
severity: 高危
type: 未授权访问
vendor: 泛微
product: 泛微E-cology
published: '2026-08-14'
poc: Public
language: http
source: https://gobysec.net/updates#
biupoc_url: https://poc.biu.life/ti/1bm_Y3phGXn3TM0JL8BYb5NLrkyzi1bNQSpsf_RhalOhLCz9D5DZJzubUnLSm4kzBhW7OZwL_epQ4O5vpNwfPIhWwTGyzJfn8Ct_5AJy1E_cbO262ZGYJPTSul7vwMM
references: []
---

# 泛微E-cology10 /papi/passport/appnew/login/appLogin 未授权访问漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/1bm_Y3phGXn3TM0JL8BYb5NLrkyzi1bNQSpsf_RhalOhLCz9D5DZJzubUnLSm4kzBhW7OZwL_epQ4O5vpNwfPIhWwTGyzJfn8Ct_5AJy1E_cbO262ZGYJPTSul7vwMM) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：未授权访问
- **影响产品**：泛微E-cology
- **收录日期**：2026-08-14
- **PoC 状态**：Public

## 描述

泛微E-cology10（Weaver E-cology10）是上海泛微网络科技股份有限公司推出的企业级协同办公平台，提供流程审批、知识管理、门户站点、公文管理、移动办公等核心功能，广泛应用于政府、金融、制造、能源等各行业的企业信息化建设。泛微E-cology10 /papi/passport/appnew/login/appLogin 接口存在未授权访问漏洞，攻击者可在未提供有效凭据的情况下获取系统管理员会话信息，包括会话标识、用户名与角色等敏感数据，进而接管系统管理权限，导致核心数据泄露与业务中断。

## PoC

```http
https://trap.biu.life/intelligence/6a7ebcf23d64272d5154f1da
```

独立文件：[`pocs/2026/2026_泛微e-cology10-papi-passport-appnew-login-applogin-未授权访问漏洞.http`](../../pocs/2026/2026_泛微e-cology10-papi-passport-appnew-login-applogin-未授权访问漏洞.http)


## 参考链接

- 来源：https://gobysec.net/updates#
- 无
