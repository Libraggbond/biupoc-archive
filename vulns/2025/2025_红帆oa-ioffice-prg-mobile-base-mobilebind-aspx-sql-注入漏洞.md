---
title: 红帆OA /ioffice/prg/Mobile/Base/MobileBind.aspx SQL 注入漏洞
cve: ''
severity: 严重
type: SQL注入
vendor: 红帆
product: 红帆OA
published: '2025-11-07'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/MpDe_rweGnrf9SH2KyIf193KJ7qO8e6d5GsuAZsqu37jAnRcJ6pc3teaKCq8v9e3w2zqq4SihG61uachhcSerd8lsWCr-pJGvOn7EL5Fhv6t6Uxr4tE
references:
- https://mrxn.net/jswz/ioffice-MobileBind-sqli.html
- https://mrxn.net/tag/sql%E6%B3%A8%E5%85%A5/page/6
- https://mrxn.net/tag/web%E5%AE%89%E5%85%A8/page/10
- https://mrxn.net/page/10
- https://mrxn.net/record/202510
---

# 红帆OA /ioffice/prg/Mobile/Base/MobileBind.aspx SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/MpDe_rweGnrf9SH2KyIf193KJ7qO8e6d5GsuAZsqu37jAnRcJ6pc3teaKCq8v9e3w2zqq4SihG61uachhcSerd8lsWCr-pJGvOn7EL5Fhv6t6Uxr4tE) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入
- **影响产品**：红帆OA
- **收录日期**：2025-11-07
- **PoC 状态**：Not yet public

## 描述

红帆OA是一款广泛应用于企业办公的协同管理软件。红帆iOffice的/ioffice/prg/Mobile/Base/MobileBind.aspx接口存在SQL注入漏洞。攻击者可通过构造恶意SQL语句，未经身份验证地获取数据库敏感信息，影响范围包括红帆iOffice系统的数据访问权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/ioffice-MobileBind-sqli.html
- https://mrxn.net/tag/sql%E6%B3%A8%E5%85%A5/page/6
- https://mrxn.net/tag/web%E5%AE%89%E5%85%A8/page/10
- https://mrxn.net/page/10
- https://mrxn.net/record/202510
