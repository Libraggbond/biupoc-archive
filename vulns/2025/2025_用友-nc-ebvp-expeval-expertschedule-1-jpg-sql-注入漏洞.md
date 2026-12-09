---
title: 用友 NC /ebvp/expeval/expertschedule;1.jpg SQL 注入漏洞
cve: ''
severity: 严重
type: SQL注入,AI
vendor: 用友
product: 用友NC
published: '2025-04-01'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/BeepaRLBK1K5xymCkMX-va80ivaCLmpCypd_SKtTzXXgBDalWOu4MMrDGkiT8NTpLydeUOP1B2jMnXes_S1a5VghoWq8m_HS1WmlEvr2FD23STU
references:
- https://mrxn.net/jswz/yonyou-nc-evalschedule-pkevalset-sqli.html
- https://www.gm7.org/archives/31921
---

# 用友 NC /ebvp/expeval/expertschedule;1.jpg SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/BeepaRLBK1K5xymCkMX-va80ivaCLmpCypd_SKtTzXXgBDalWOu4MMrDGkiT8NTpLydeUOP1B2jMnXes_S1a5VghoWq8m_HS1WmlEvr2FD23STU) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入,AI
- **影响产品**：用友NC
- **收录日期**：2025-04-01
- **PoC 状态**：Not yet public

## 描述

用友&nbsp;NC 是一种商业级的企业资源规划，为企业提供全面的管理解决方案，包括财务管理、采购管理、销售管理、人力资源管理等功能，基于云原生架构，深度应用新一代数字技术，打造开放、 互联、融合、智能的一体化云平台，支持公有云、混合云、专属云的灵活部署模式。聚焦数字化管理、数字化经营、数字化平台等三大企业数字化转型战略方向，提供涵盖数字营销、智能制造、财务共享、人力共享与协同，智慧采购、数字中台等18大解决方案，助力大型企业全面落地数字化和业务流程优化。用友NC电子商务平台的&nbsp;pkevalset&nbsp;参数存在SQL注入漏洞，未经身份验证的恶意攻击者利用 SQL 注入漏洞获取数据库中的信息（例如管理员后台密码、站点用户个人信息）之外，攻击者甚至可以在高权限下向服务器写入命令，进一步获取服务器系统权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/yonyou-nc-evalschedule-pkevalset-sqli.html
- https://www.gm7.org/archives/31921
