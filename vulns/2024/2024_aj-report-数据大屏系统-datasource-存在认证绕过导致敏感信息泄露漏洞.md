---
title: AJ-Report 数据大屏系统 dataSource 存在认证绕过导致敏感信息泄露漏洞
cve: ''
severity: 高危
type: 信息泄漏
vendor: anji-plus
product: AJ-Report
published: '2024-06-28'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/B-faFBYQFAQ0yk2VqpwoAF7txl23tfqNW5l_0d4CZ5yFsiviGvq_LB0RKn0khidW-nZHbEm8xbwb4-YXzfk2YSToRnHUsO-t3j-6gF3yVP7DUxVmxeqqR2l9udLOScY6eT_cLZknqOvY-eo2XoYv8nPXPA
references:
- https://www.ddpoc.com/DVB-2024-7358.html
---

# AJ-Report 数据大屏系统 dataSource 存在认证绕过导致敏感信息泄露漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/B-faFBYQFAQ0yk2VqpwoAF7txl23tfqNW5l_0d4CZ5yFsiviGvq_LB0RKn0khidW-nZHbEm8xbwb4-YXzfk2YSToRnHUsO-t3j-6gF3yVP7DUxVmxeqqR2l9udLOScY6eT_cLZknqOvY-eo2XoYv8nPXPA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：信息泄漏
- **影响产品**：AJ-Report
- **收录日期**：2024-06-28
- **PoC 状态**：Not yet public

## 描述

西安新视窗科技有限公司的AJ-Report数据大屏系统是一个完全开源的BI（商业智能）平台。该系统支持酷炫的大屏展示，能够随时随地掌控业务动态，让每个决策都有数据支撑。AJ-Report开源数据大屏dataSource 存在信息泄露漏洞，未经身份验证的远程攻击者可以利用此类漏洞获取后台账号密码已经数据库连接信息，进一步利用可获取服务器权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2024-7358.html
