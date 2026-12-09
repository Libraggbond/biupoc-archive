---
title: 用友NC /portal/pt/M0dUlE/redeploy SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入,盲注
vendor: 用友
product: 用友NC
published: '2026-04-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Ik59AatJAB1LGtOvd-WREkGppKg5xWH9_mpW-h3564pR1Ae--_fUEZRo82MRnjnYOLdF95pRcKpBZ0q2Aj6mxG328cYq6UWLxTTurXY
references:
- https://mrxn.net/jswz/yonyou-nc-M0dUlE-redeploy-id-sqli.html
- https://mrxn.net/tag/%E7%94%A8%E5%8F%8B/page/3
- https://github.com/j2ekim/YonyouNC_Tip
- https://www.cnblogs.com/0day-li/p/19007070
- https://mrxn.net/jswz/yonyou-nc-setting-renew-pageName-pageModule-sqli.html
---

# 用友NC /portal/pt/M0dUlE/redeploy SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Ik59AatJAB1LGtOvd-WREkGppKg5xWH9_mpW-h3564pR1Ae--_fUEZRo82MRnjnYOLdF95pRcKpBZ0q2Aj6mxG328cYq6UWLxTTurXY) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入,盲注
- **影响产品**：用友NC
- **收录日期**：2026-04-14
- **PoC 状态**：Not yet public

## 描述

用友NC（Yonyou NC）是用友网络科技股份有限公司面向大型企业集团推出的企业级ERP管理平台，采用多层架构设计，涵盖财务管理、供应链管理、人力资源管理、资产管理、项目管理等核心业务模块，支持多组织、多账簿、多币种的复杂业务场景，广泛应用于制造、能源、交通、金融等国民经济重点行业。用友NC的/portal/pt/M0dUlE/redeploy接口存在SQL时间盲注漏洞，攻击者可以通过构造恶意的id参数，利用Oracle数据库的DBMS_PIPE.RECEIVE_MESSAGE函数进行时间延迟注入，从而逐位猜解数据库敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/yonyou-nc-M0dUlE-redeploy-id-sqli.html
- https://mrxn.net/tag/%E7%94%A8%E5%8F%8B/page/3
- https://github.com/j2ekim/YonyouNC_Tip
- https://www.cnblogs.com/0day-li/p/19007070
- https://mrxn.net/jswz/yonyou-nc-setting-renew-pageName-pageModule-sqli.html
