---
title: 用友 U8 CRM /ajax/getsrvtemplate.php/getproductdata SQL 注入漏洞
cve: ''
severity: 严重
type: SQL注入,盲注
vendor: 用友
product: 用友U8 CRM
published: '2025-11-21'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/JyYjwRImxUQzXCA5YvcZk4H6v70R_puCjhlQ86k706CRqSCygrIevr2knraPKFa5CVPg5l05GIHUySjPIz97Y-Jn5QvvtSaUCngTpWnrG2wKHzbMwMrBED-jsPUtEA
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8-CRM%E7%B3%BB%E7%BB%9Fgetufvouchdata.php%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://mrxn.net/jswz/yonyon-u8crm-borrowout-ajaxgetborrowdata-sqli.html
- https://ddpoc.com/DVB-2024-8496.html
- https://github.com/Sec-Fork/POC-20240918/blob/main/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8-CRM%E7%B3%BB%E7%BB%9FchkService.php%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://github.com/adysec/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8-CRM%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3attrlist%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://github.com/zan8in/wy876-POC
---

# 用友 U8 CRM /ajax/getsrvtemplate.php/getproductdata SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/JyYjwRImxUQzXCA5YvcZk4H6v70R_puCjhlQ86k706CRqSCygrIevr2knraPKFa5CVPg5l05GIHUySjPIz97Y-Jn5QvvtSaUCngTpWnrG2wKHzbMwMrBED-jsPUtEA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入,盲注
- **影响产品**：用友U8 CRM
- **收录日期**：2025-11-21
- **PoC 状态**：Not yet public

## 描述

用友U8 CRM系统的getsrvtemplate.php接口存在SQL注入漏洞，攻击者可通过ProductID参数构造恶意SQL语句操控数据库，可能导致数据泄露、篡改或破坏。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8-CRM%E7%B3%BB%E7%BB%9Fgetufvouchdata.php%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://mrxn.net/jswz/yonyon-u8crm-borrowout-ajaxgetborrowdata-sqli.html
- https://ddpoc.com/DVB-2024-8496.html
- https://github.com/Sec-Fork/POC-20240918/blob/main/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8-CRM%E7%B3%BB%E7%BB%9FchkService.php%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://github.com/adysec/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8-CRM%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3attrlist%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://github.com/zan8in/wy876-POC
