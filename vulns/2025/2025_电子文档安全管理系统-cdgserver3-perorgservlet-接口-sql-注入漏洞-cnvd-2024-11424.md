---
title: 电子文档安全管理系统 /CDGServer3/PerOrgServlet 接口 SQL 注入漏洞（CNVD-2024-11424）
cve: ''
severity: 高危
type: SQL注入,两高一弱2025,盲注
vendor: ''
product: 电子文档安全管理系统
published: '2025-08-22'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/UFflMEPMaXkORxKqh2MbURMizdkeG77mOo7l9GhKS3s9wHMpnCmTqRM3hF_u2OQOGfaqzEQ7dRcCFtNHZBcuWLYIa9u16m-qUI_D6e5vql_0nv2WMyCHTGU0-bTzaa0vFgE5ZZ41q3sBX8MqXx1iP6TpYNdXV1jgWj48KkrmqNM
references:
- https://security.zone.ci/aliyun/ali_nonvd/364174.html
- https://update.nsfocus.com/update/listCdgDetail/v/new-system5.6.2
- https://ddpoc.com/DVB-2024-8411.html
- https://cn-sec.com/archives/3513111.html
- https://www.cnvd.org.cn/flaw/show/CNVD-2024-11424
---

# 电子文档安全管理系统 /CDGServer3/PerOrgServlet 接口 SQL 注入漏洞（CNVD-2024-11424）

> 数据来源：[BiuPoC](https://poc.biu.life/ti/UFflMEPMaXkORxKqh2MbURMizdkeG77mOo7l9GhKS3s9wHMpnCmTqRM3hF_u2OQOGfaqzEQ7dRcCFtNHZBcuWLYIa9u16m-qUI_D6e5vql_0nv2WMyCHTGU0-bTzaa0vFgE5ZZ41q3sBX8MqXx1iP6TpYNdXV1jgWj48KkrmqNM) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入,两高一弱2025,盲注
- **影响产品**：电子文档安全管理系统
- **收录日期**：2025-08-22
- **PoC 状态**：Not yet public

## 描述

亿赛通电子文档安全管理系统是一款专为政府、金融和企业机构设计的电子文档安全管理系统，提供全生命周期的数据保护。/CDGServer3/PerOrgServlet 接口存在SQL注入漏洞，攻击者可以通过构造恶意SQL语句，未经授权访问数据库，获取敏感信息，篡改数据或破坏数据库的完整性，可能导致企业核心数据泄露或业务中断。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://security.zone.ci/aliyun/ali_nonvd/364174.html
- https://update.nsfocus.com/update/listCdgDetail/v/new-system5.6.2
- https://ddpoc.com/DVB-2024-8411.html
- https://cn-sec.com/archives/3513111.html
- https://www.cnvd.org.cn/flaw/show/CNVD-2024-11424
