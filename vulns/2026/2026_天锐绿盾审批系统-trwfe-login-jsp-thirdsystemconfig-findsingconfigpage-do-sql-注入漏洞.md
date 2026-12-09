---
title: 天锐绿盾审批系统 /trwfe/login.jsp/..;/thirdSystemConfig/findSingConfigPage.do SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入,盲注
vendor: 天锐绿盾
product: 天锐绿盾
published: '2026-07-24'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/wmGdAJKjERyzeMBG6UjIFhw4p36vyd4esNOQXoj6swVsiksFVRbhi-XwLnWF8rzW7tDZvbzOkoiiAI1WToNR2EgTQKZ7PEPZ6O7iCF--llJWbDsCoOEIGxgK61tAWXvYQWMJEdEWFUZIGFIJoOSkt55pcho63qF9V1yaM0Zw
references:
- https://gobysec.net/updates#
---

# 天锐绿盾审批系统 /trwfe/login.jsp/..;/thirdSystemConfig/findSingConfigPage.do SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/wmGdAJKjERyzeMBG6UjIFhw4p36vyd4esNOQXoj6swVsiksFVRbhi-XwLnWF8rzW7tDZvbzOkoiiAI1WToNR2EgTQKZ7PEPZ6O7iCF--llJWbDsCoOEIGxgK61tAWXvYQWMJEdEWFUZIGFIJoOSkt55pcho63qF9V1yaM0Zw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入,盲注
- **影响产品**：天锐绿盾
- **收录日期**：2026-07-24
- **PoC 状态**：Not yet public

## 描述

天锐绿盾审批系统是厦门天锐科技有限公司推出的一款企业级审批管理平台，是天锐绿盾数据防泄漏（DLP）产品体系的重要组成部分。该系统面向企事业单位的审批流程管理需求，涵盖业务审批、流程配置、权限管理等核心功能模块，支持多级审批、自定义流程和第三方系统对接，广泛应用于政府、金融、制造、能源等对数据安全要求较高的行业。天锐绿盾审批系统 findSingConfigPage 接口存在SQL注入漏洞，攻击者可利用该漏洞获取数据库敏感信息，造成敏感数据泄露。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#
