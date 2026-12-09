---
title: Magnolia CMS /.magnolia/admincentral 默认口令漏洞
cve: ''
severity: 严重
type: 默认口令
vendor: magnolia-cms
product: Magnolia CMS
published: '2026-04-30'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/vm01qHkcrS6gqBaZnZy_CD97Mp8G6YD7AoSysVdVeyLCToDn6RUNednsnNqbu2dY52S-lTHHo0gL0pL6382Ub8iNNv2QZxhhRmDq
references:
- https://docs.magnolia-cms.com/product-docs/Administration/Security/Security-best-practices/
- https://docs.magnolia-cms.com/product-docs/Administration/Security/Set-superuser-password/
- https://docs.magnolia-cms.com/product-docs/6.2/Administration/Security/Default-roles-groups-and-users/
- https://github.com/mbadanoiu/CVE-2021-46366
- https://docs.magnolia-cms.com/product-docs/Authoring/Logging-in/
- https://nvd.nist.gov/vuln/detail/CVE-2021-46364
- https://www.exploit-db.com/exploits/50976
- https://docs.magnolia-cms.com/product-docs/Modules/List-of-modules/Admincentral-module/
---

# Magnolia CMS /.magnolia/admincentral 默认口令漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/vm01qHkcrS6gqBaZnZy_CD97Mp8G6YD7AoSysVdVeyLCToDn6RUNednsnNqbu2dY52S-lTHHo0gL0pL6382Ub8iNNv2QZxhhRmDq) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：默认口令
- **影响产品**：Magnolia CMS
- **收录日期**：2026-04-30
- **PoC 状态**：Not yet public

## 描述

Magnolia CMS 是 Magnolia International Ltd. 开发的企业级内容管理系统（CMS），提供直观的 Web 界面用于管理网站内容、数字资产和多语言内容发布。该产品支持多站点管理、工作流审批、版本控制、个性化内容和集成能力，广泛应用于企业网站、电子商务平台和数字体验管理项目。Magnolia CMS /.magnolia/admincentral 接口存在默认口令漏洞，攻击者可利用默认凭据获取管理员权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://docs.magnolia-cms.com/product-docs/Administration/Security/Security-best-practices/
- https://docs.magnolia-cms.com/product-docs/Administration/Security/Set-superuser-password/
- https://docs.magnolia-cms.com/product-docs/6.2/Administration/Security/Default-roles-groups-and-users/
- https://github.com/mbadanoiu/CVE-2021-46366
- https://docs.magnolia-cms.com/product-docs/Authoring/Logging-in/
- https://nvd.nist.gov/vuln/detail/CVE-2021-46364
- https://www.exploit-db.com/exploits/50976
- https://docs.magnolia-cms.com/product-docs/Modules/List-of-modules/Admincentral-module/
