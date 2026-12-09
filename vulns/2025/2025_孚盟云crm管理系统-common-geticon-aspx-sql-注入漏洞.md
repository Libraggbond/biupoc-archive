---
title: 孚盟云CRM管理系统 /Common/GetIcon.aspx SQL 注入漏洞
cve: ''
severity: 严重
type: SQL注入,HW-2025
vendor: 孚盟云
product: 孚盟云CRM管理系统
published: '2025-07-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/e_by1NCQR69gqz1Gos68WwohRvorDOhf0JTA65tpCeddpao486KPVkDDdXQiw8Cg_6SJ3dJy4AKRXNBGpLnAIMoZGr9mkGETN4g9Fy_DLTgmShb4orCfc0s
references:
- https://mrxn.net/jswz/fumacrm-geticon-fuid-sqli.html
- https://cn-sec.com/archives/4391740.html
- https://github.com/kk12-30/2025hvv
- https://www.ddpoc.com/DVB-2025-9616.html
- https://nosec.org/m/share/5895.html
- https://cn-sec.com/archives/4253444.html
- https://www.gm7.org/archives/15426
- https://adg.csdn.net/694cfdbb5b9f5f31781ac04d.html
---

# 孚盟云CRM管理系统 /Common/GetIcon.aspx SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/e_by1NCQR69gqz1Gos68WwohRvorDOhf0JTA65tpCeddpao486KPVkDDdXQiw8Cg_6SJ3dJy4AKRXNBGpLnAIMoZGr9mkGETN4g9Fy_DLTgmShb4orCfc0s) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入,HW-2025
- **影响产品**：孚盟云CRM管理系统
- **收录日期**：2025-07-14
- **PoC 状态**：Not yet public

## 描述

孚盟云是一款由上海孚盟软件公司开发的云服务管理平台，提供多种企业级服务。其 GetIcon.aspx 接口存在 SQL 注入漏洞，攻击者可以通过构造恶意 SQL 语句，未经授权访问数据库，获取敏感信息或对数据库进行破坏性操作。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/fumacrm-geticon-fuid-sqli.html
- https://cn-sec.com/archives/4391740.html
- https://github.com/kk12-30/2025hvv
- https://www.ddpoc.com/DVB-2025-9616.html
- https://nosec.org/m/share/5895.html
- https://cn-sec.com/archives/4253444.html
- https://www.gm7.org/archives/15426
- https://adg.csdn.net/694cfdbb5b9f5f31781ac04d.html
