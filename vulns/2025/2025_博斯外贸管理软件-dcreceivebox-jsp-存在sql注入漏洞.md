---
title: 博斯外贸管理软件 DCreceiveBox.jsp 存在SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: 博斯外贸管理软件
published: '2025-04-01'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/H9QQ0MAHqXh-TQ2nouROiiJGoWt29aJeIYudDN0qlWk6dXclwdqUPgSW20iT9VrWNC381LRkp-N2cKWcAMslypuZc7xAyr5-HY5MwcEhIsiiuecKC6eMNh_j
references:
- https://mrxn.net/jswz/51boss-crm-module-DCreceiveBox-sqli.html
- https://www.ddpoc.com/DVB-2025-9027.html
- https://cn-sec.com/archives/4149362.html
- https://www.wlaqsys.com/archives/12729
- https://mrxn.net/record/202503
- https://cn-sec.com/archives/3937758.html
- https://github.com/Mr-xn/Penetration_Testing_POC
---

# 博斯外贸管理软件 DCreceiveBox.jsp 存在SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/H9QQ0MAHqXh-TQ2nouROiiJGoWt29aJeIYudDN0qlWk6dXclwdqUPgSW20iT9VrWNC381LRkp-N2cKWcAMslypuZc7xAyr5-HY5MwcEhIsiiuecKC6eMNh_j) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：博斯外贸管理软件
- **收录日期**：2025-04-01
- **PoC 状态**：Not yet public

## 描述

博斯外贸管理软件是杭州博思软件开发有限公司最早进入外贸软件行业开发的，面临移动互联网的时代，于2016年全新推出移动版系列软件。博斯外贸管理软件 V6.0DCreceiveBox.jsp 接口存在SQL注入漏洞，未经身份验证的远程攻击者除了可以利用 SQL注入漏洞获取数据库中的信息（例如，管理员后台密码、站点的用户个人信息）之外，甚至在高权限的情况可向服务器中写入木马，进一步获取服务器系统权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/51boss-crm-module-DCreceiveBox-sqli.html
- https://www.ddpoc.com/DVB-2025-9027.html
- https://cn-sec.com/archives/4149362.html
- https://www.wlaqsys.com/archives/12729
- https://mrxn.net/record/202503
- https://cn-sec.com/archives/3937758.html
- https://github.com/Mr-xn/Penetration_Testing_POC
