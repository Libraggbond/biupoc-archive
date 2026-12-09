---
title: 用友NC /portal/pt/oacoSchedulerEvents/changeEvent SQL 注入漏洞
cve: ''
severity: 严重
type: SQL注入,盲注,两高一弱2025
vendor: 用友
product: 用友NC
published: '2025-08-22'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Pq55NxwcRHE7sCX6Fe1ZskVP1WcrEJwadeqf_KlFyGTLluHov5kuOBB2OIAfiAlv6LMBFP51pzeGs8QdEFCYFitebnMlUiH-ruUEUsdQqTZu8qoQfEcVVlHH
references:
- https://mrxn.net/jswz/yonyou-nc-oacoSchedulerEvents-changeEvent-sqli.html
- https://cn-sec.com/archives/4221978.html
- https://github.com/kk12-30/2025hvv
- https://www.cnblogs.com/0day-li/p/19007070
- https://cn-sec.com/archives/2842812.html
- https://mrxn.net/jswz/yonyou-nc-oacoSchedulerEvents-agent-sqli.html
---

# 用友NC /portal/pt/oacoSchedulerEvents/changeEvent SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Pq55NxwcRHE7sCX6Fe1ZskVP1WcrEJwadeqf_KlFyGTLluHov5kuOBB2OIAfiAlv6LMBFP51pzeGs8QdEFCYFitebnMlUiH-ruUEUsdQqTZu8qoQfEcVVlHH) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入,盲注,两高一弱2025
- **影响产品**：用友NC
- **收录日期**：2025-08-22
- **PoC 状态**：Not yet public

## 描述

用友NC是一款由用友网络科技股份有限公司开发的企业管理软件，广泛应用于企业资源计划（ERP）和财务管理等领域。用友NC的 /portal/pt/oacoSchedulerEvents/changeEvent 接口存在SQL注入漏洞，攻击者可以通过构造恶意的SQL语句，未经授权访问数据库，获取敏感信息或对数据库进行破坏性操作。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/yonyou-nc-oacoSchedulerEvents-changeEvent-sqli.html
- https://cn-sec.com/archives/4221978.html
- https://github.com/kk12-30/2025hvv
- https://www.cnblogs.com/0day-li/p/19007070
- https://cn-sec.com/archives/2842812.html
- https://mrxn.net/jswz/yonyou-nc-oacoSchedulerEvents-agent-sqli.html
