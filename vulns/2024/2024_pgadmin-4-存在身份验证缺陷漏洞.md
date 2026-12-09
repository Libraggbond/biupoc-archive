---
title: pgAdmin 4 存在身份验证缺陷漏洞
cve: ''
severity: 严重
type: 未授权访问
vendor: ''
product: pgAdmin
published: '2024-09-25'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/-NE29_HXhmb6U-7jXY7X61Tli2uyG8eHb4pFPcDhltA0q_nnl7FPcuqzpYDCCDy8uu4f0Ze8rkZ24QJT5y4Zqe8Plw
references:
- https://nvd.nist.gov/vuln/detail/CVE-2024-9014
- https://op-c.net/blog/vulnerability-in-pgadmins-oauth2-authentication-mechanism-cve-2024-9014/
- https://pentest-tools.com/vulnerabilities-exploits/pgadmin-4-authentication-bypass_23148
- https://app.opencve.io/cve/?product=pgadmin_4&vendor=postgresql
- https://www.venustech.com.cn/new_type/aqtg/20240925/27918.html
- https://www.yingjikeji.cn/sys-nd/487.html
- https://www.cybersec-gd.cn/service/1858.html
- https://www.ithome.com.tw/news/165202
---

# pgAdmin 4 存在身份验证缺陷漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/-NE29_HXhmb6U-7jXY7X61Tli2uyG8eHb4pFPcDhltA0q_nnl7FPcuqzpYDCCDy8uu4f0Ze8rkZ24QJT5y4Zqe8Plw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：未授权访问
- **影响产品**：pgAdmin
- **收录日期**：2024-09-25
- **PoC 状态**：Not yet public

## 描述

pgAdmin是一个用于开源数据库 PostgreSQL 的开源管理和开发平台。pgAdmin 8.11及之前版本存在安全漏洞，该漏洞源于允许攻击者获取客户端ID和机密，导致未经授权访问用户数据。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2024-9014
- https://op-c.net/blog/vulnerability-in-pgadmins-oauth2-authentication-mechanism-cve-2024-9014/
- https://pentest-tools.com/vulnerabilities-exploits/pgadmin-4-authentication-bypass_23148
- https://app.opencve.io/cve/?product=pgadmin_4&vendor=postgresql
- https://www.venustech.com.cn/new_type/aqtg/20240925/27918.html
- https://www.yingjikeji.cn/sys-nd/487.html
- https://www.cybersec-gd.cn/service/1858.html
- https://www.ithome.com.tw/news/165202
