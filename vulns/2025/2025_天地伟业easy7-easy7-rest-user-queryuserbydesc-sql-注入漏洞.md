---
title: 天地伟业Easy7 /Easy7/rest/user/queryUserbyDesc SQL 注入漏洞
cve: ''
severity: 严重
type: SQL注入
vendor: 天地伟业
product: 天地伟业Easy7
published: '2025-12-05'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/ke4aLtKnY9sgpauhrJGKjbNwUlzwFTQmZ5RPL1jd80A0pJDjmJfSJw98TMjd9_ukdOpmSfPZNUT8X-uU59e-nqiZCRjo7MjXKqKRx6Ahz7KDTdpiB0IZTWI
references:
- https://mrxn.net/jswz/easy7-user-queryUserbyDesc-sqli.html
- https://www.gm7.org/archives/13769
- https://ddpoc.com/DVB-2025-10409.html
- https://security.zone.ci/secarticles/wx/502366.html
- https://www.gm7.org/archives/25794
- https://github.com/Mr-xn/Penetration_Testing_POC/blob/master/README.md
---

# 天地伟业Easy7 /Easy7/rest/user/queryUserbyDesc SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ke4aLtKnY9sgpauhrJGKjbNwUlzwFTQmZ5RPL1jd80A0pJDjmJfSJw98TMjd9_ukdOpmSfPZNUT8X-uU59e-nqiZCRjo7MjXKqKRx6Ahz7KDTdpiB0IZTWI) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入
- **影响产品**：天地伟业Easy7
- **收录日期**：2025-12-05
- **PoC 状态**：Not yet public

## 描述

天地伟业Easy7是一款用于视频监控管理的软件系统。该系统的 /Easy7/rest/user/queryUserbyDesc 接口存在SQL注入漏洞，攻击者可以通过构造恶意请求执行任意SQL语句，可能导致敏感信息泄露或数据库被篡改。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/easy7-user-queryUserbyDesc-sqli.html
- https://www.gm7.org/archives/13769
- https://ddpoc.com/DVB-2025-10409.html
- https://security.zone.ci/secarticles/wx/502366.html
- https://www.gm7.org/archives/25794
- https://github.com/Mr-xn/Penetration_Testing_POC/blob/master/README.md
