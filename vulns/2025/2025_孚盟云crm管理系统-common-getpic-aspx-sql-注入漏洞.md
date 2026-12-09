---
title: 孚盟云CRM管理系统 /Common/GetPic.aspx SQL 注入漏洞
cve: ''
severity: 严重
type: SQL注入,HW-2025
vendor: 孚盟云
product: 孚盟云CRM
published: '2025-07-18'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/3veSVJ_VcmbAxZMArEGqbrR2fVdgUzYz3djamN3OmG6RyOAlP-ybBaAhYW0rblq6i1c6B3HZCT_UOCrSZfdxrYgsyK8agU0bqtdHHOdP8R6pOxddyXsqBA
references:
- https://mrxn.net/jswz/fumacrm-GetPic-FUID-sqli.html
- https://nosec.org/m/share/5899.html
- https://mrxn.net/tag/%E6%BC%8F%E6%B4%9E/page/15
- https://github.com/Mr-xn/Penetration_Testing_POC
- https://cn-sec.com/archives/tag/crm/page/2
---

# 孚盟云CRM管理系统 /Common/GetPic.aspx SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/3veSVJ_VcmbAxZMArEGqbrR2fVdgUzYz3djamN3OmG6RyOAlP-ybBaAhYW0rblq6i1c6B3HZCT_UOCrSZfdxrYgsyK8agU0bqtdHHOdP8R6pOxddyXsqBA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入,HW-2025
- **影响产品**：孚盟云CRM
- **收录日期**：2025-07-18
- **PoC 状态**：Not yet public

## 描述

孚盟云是一款由上海孚盟软件公司开发的云服务管理平台，提供多种企业级服务。其 GetPic.aspx 接口存在 SQL 注入漏洞，攻击者可以通过构造恶意 SQL 语句，未经授权访问数据库，获取敏感信息或对数据库进行破坏性操作。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/fumacrm-GetPic-FUID-sqli.html
- https://nosec.org/m/share/5899.html
- https://mrxn.net/tag/%E6%BC%8F%E6%B4%9E/page/15
- https://github.com/Mr-xn/Penetration_Testing_POC
- https://cn-sec.com/archives/tag/crm/page/2
