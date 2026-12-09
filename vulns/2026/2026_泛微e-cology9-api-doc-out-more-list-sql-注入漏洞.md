---
title: 泛微E-cology9 /api/doc/out/more/list SQL 注入漏洞
cve: ''
severity: 严重
type: SQL注入,盲注
vendor: 泛微
product: ''
published: '2026-10-26'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/-VyOpYBnUkSZuds5wubEishukhy1UerEctrPbufnF48mrBsJQ9qtMFuis35hQa1NFHQd0IW2u5lqjv_cJGPA8SmZAEJCtvsxgdpiU7MyqBRxKw
references:
- https://gobysec.net/updates#
---

# 泛微E-cology9 /api/doc/out/more/list SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/-VyOpYBnUkSZuds5wubEishukhy1UerEctrPbufnF48mrBsJQ9qtMFuis35hQa1NFHQd0IW2u5lqjv_cJGPA8SmZAEJCtvsxgdpiU7MyqBRxKw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入,盲注
- **收录日期**：2026-10-26
- **PoC 状态**：Not yet public

## 描述

泛微E-cology（Weaver E-cology）是泛微网络科技股份有限公司推出的企业级协同办公自动化系统（OA），面向中大型企业提供流程管理、文档管理、人事管理、门户管理等全面的信息化解决方案，以智能化、平台化和全程数字化为特点，广泛应用于政府、金融、制造、能源等行业。泛微E-cology9 在补丁版本低于 v10.76 情况下，/api/doc/out/more/list 接口存在SQL注入漏洞，前台无需认证即可触发，攻击者可利用该漏洞获取数据库敏感信息，并可能进一步配合数据库功能写入Webshell，获取服务器权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#
