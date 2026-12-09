---
title: 易宝OA ExecuteQueryForDataSetBinary SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 易宝
product: 易宝OA
published: '2024-04-05'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/z9eDt-E_4sx4DbspJY96Z051d4L1dAnYgn9s2KFQ3c0inD-ez1WoDU4tEmp7U5XWE7OshwV5jRE6Sa1bGhdmhDiGOKeuwKF1Od2ZMIW74lM
references:
- https://www.ddpoc.com/DVB-2024-6630.html
---

# 易宝OA ExecuteQueryForDataSetBinary SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/z9eDt-E_4sx4DbspJY96Z051d4L1dAnYgn9s2KFQ3c0inD-ez1WoDU4tEmp7U5XWE7OshwV5jRE6Sa1bGhdmhDiGOKeuwKF1Od2ZMIW74lM) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：易宝OA
- **收录日期**：2024-04-05
- **PoC 状态**：Not yet public

## 描述

易宝OA ExecuteQueryForDataSetBinary接口处存在SQL注入漏洞，未经身份认证的攻击者可以通过此漏洞获取数据库敏感信息，用户名密码等凭据，进一步利用可获取服务器权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2024-6630.html
