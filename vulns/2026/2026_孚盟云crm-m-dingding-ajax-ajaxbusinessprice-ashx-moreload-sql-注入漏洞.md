---
title: 孚盟云CRM /m/Dingding/Ajax/AjaxBusinessPrice.ashx moreLoad SQL 注入漏洞
cve: ''
severity: 严重
type: SQL注入
vendor: 孚盟云
product: 孚盟云CRM
published: '2026-01-23'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/1Eym7u6CJHcQDBuu36UM6ENY7NLiAe0_W51z3PLvPH_rAsQXXzxmYynLf2H3jc36xb-svoGmGsCrbNMeB5LQGYbWIwEqJ9-8qPUNO_rPVXyJorf9uyC8A0sYtwYdH_GuLaL1
references:
- https://mrxn.net/jswz/fumacrm-Dingding-Ajax-AjaxBusinessPrice-sqli.html
- https://cn-sec.com/archives/4587811.html
---

# 孚盟云CRM /m/Dingding/Ajax/AjaxBusinessPrice.ashx moreLoad SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/1Eym7u6CJHcQDBuu36UM6ENY7NLiAe0_W51z3PLvPH_rAsQXXzxmYynLf2H3jc36xb-svoGmGsCrbNMeB5LQGYbWIwEqJ9-8qPUNO_rPVXyJorf9uyC8A0sYtwYdH_GuLaL1) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入
- **影响产品**：孚盟云CRM
- **收录日期**：2026-01-23
- **PoC 状态**：Not yet public

## 描述

孚盟云 CRM 系统中，/m/Dingding/Ajax/AjaxBusinessPrice.ashx 接口的 moreLoad 方法存在 SQL 注入漏洞，该接口在处理用户传入参数时未进行有效的过滤和参数化处理，攻击者可构造恶意 SQL 语句注入后台数据库查询，从而在未授权的情况下获取数据库中的敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/fumacrm-Dingding-Ajax-AjaxBusinessPrice-sqli.html
- https://cn-sec.com/archives/4587811.html
