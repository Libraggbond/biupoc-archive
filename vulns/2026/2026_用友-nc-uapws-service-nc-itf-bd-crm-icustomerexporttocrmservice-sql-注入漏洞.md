---
title: 用友 NC /uapws/service/nc.itf.bd.crm.ICustomerExportToCrmService SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 用友
product: 用友NC
published: '2026-04-24'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/ICSruplHRlisdNoE6gAEbCkviPlV1PTJFyWIqC-2EgJ9z1Cx3sU2utJjJtpZmZ0F93rynXkEDMcQEuxeTG80PMyof3zP6RtOsv-syDtU4l2XztR1p6ulCITLtjbM76cm52OzFLCpEZs
references:
- https://qkl.seebug.org/vuldb/ssvid-93396
- https://wy.zone.ci/bug_detail.php?wybug_id=wooyun-2016-0197897
- http://wooyun.2xss.cc/bug_detail.php?wybug_id=wooyun-2016-0197897
- https://github.com/ffffffff0x/1earn/blob/master/1earn/Security/RedTeam/Web%E5%AE%89%E5%85%A8/BS-Exploits.md
---

# 用友 NC /uapws/service/nc.itf.bd.crm.ICustomerExportToCrmService SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ICSruplHRlisdNoE6gAEbCkviPlV1PTJFyWIqC-2EgJ9z1Cx3sU2utJjJtpZmZ0F93rynXkEDMcQEuxeTG80PMyof3zP6RtOsv-syDtU4l2XztR1p6ulCITLtjbM76cm52OzFLCpEZs) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：用友NC
- **收录日期**：2026-04-24
- **PoC 状态**：Not yet public

## 描述

用友NC（Yonyou NC）是用友网络科技股份有限公司面向大型企业集团推出的企业级ERP管理平台，是大型企业数字化转型的首选平台。该产品采用多层架构设计，涵盖财务管理、供应链管理、人力资源管理、资产管理等核心业务模块，支持多组织、多账簿、多币种的复杂业务场景，广泛应用于制造、能源、交通、金融等国民经济重点行业。用友NC /uapws/service/nc.itf.bd.crm.ICustomerExportToCrmService 接口存在SQL注入漏洞，攻击者可获取数据库敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://qkl.seebug.org/vuldb/ssvid-93396
- https://wy.zone.ci/bug_detail.php?wybug_id=wooyun-2016-0197897
- http://wooyun.2xss.cc/bug_detail.php?wybug_id=wooyun-2016-0197897
- https://github.com/ffffffff0x/1earn/blob/master/1earn/Security/RedTeam/Web%E5%AE%89%E5%85%A8/BS-Exploits.md
