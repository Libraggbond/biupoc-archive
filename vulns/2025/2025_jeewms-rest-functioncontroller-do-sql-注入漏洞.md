---
title: JeeWMS /rest/../functionController.do SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入,HW-2025
vendor: jeewms
product: Jee
published: '2025-07-21'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/RfVUCg4wUC2qxG0rT163Md3QjcPHVIQO6xtiwIcaD4k5ExrnZbP4QOzjgx5mdRoYT55EEw2uFZEhontIi906ItOzMplOJUQexGhaLvbPJA
references:
- https://nosec.org/m/share/5901.html
- https://www.tutusec.com/2273.html
- https://www.tutusec.com/category/%E6%BC%8F%E6%B4%9E%E6%83%85%E6%8A%A5?orderby=views
- https://gitee.com/erzhongxmu/JEEWMS/issues/IBFTVK
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/JEEWMS/JEEWMS%E7%B3%BB%E7%BB%9FcgReportController.do%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://mrxn.net/jswz/JeeWMS-cgAutoListController-sort-order-sqli.html
---

# JeeWMS /rest/../functionController.do SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/RfVUCg4wUC2qxG0rT163Md3QjcPHVIQO6xtiwIcaD4k5ExrnZbP4QOzjgx5mdRoYT55EEw2uFZEhontIi906ItOzMplOJUQexGhaLvbPJA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入,HW-2025
- **影响产品**：Jee
- **收录日期**：2025-07-21
- **PoC 状态**：Not yet public

## 描述

Jeewms是一款企业级的Web管理系统，提供多种功能模块以支持企业管理需求。JeeWMS的 /rest/../functionController.do 接口存在SQL注入漏洞，攻击者可以通过构造恶意的SQL语句，未经授权地访问数据库中的敏感信息，甚至可能完全控制数据库。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nosec.org/m/share/5901.html
- https://www.tutusec.com/2273.html
- https://www.tutusec.com/category/%E6%BC%8F%E6%B4%9E%E6%83%85%E6%8A%A5?orderby=views
- https://gitee.com/erzhongxmu/JEEWMS/issues/IBFTVK
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/JEEWMS/JEEWMS%E7%B3%BB%E7%BB%9FcgReportController.do%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://mrxn.net/jswz/JeeWMS-cgAutoListController-sort-order-sqli.html
