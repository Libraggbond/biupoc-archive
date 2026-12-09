---
title: 孚盟云CRM /LicMould.ashx SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 孚盟云
product: 孚盟CRM
published: '2025-07-07 18:23:30'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/tten1Zw0vNwnKMbi9EpJ7CeYbRL6PtfOp3JQS_ojckCkcrYVZ9-TIEnNWuLKFdieUqJRwhs3ZlXP5xL6M_ecHdsc3VsRDw
references:
- https://mrxn.net/jswz/fumacrm-LicMould-sqli.html
- https://github.com/kk12-30/2025hvv
- https://adg.csdn.net/694cfdbb5b9f5f31781ac04d.html
- https://www.wlaqsys.com/archives/12028
- https://mrxn.net/tag/%E6%BC%8F%E6%B4%9E/page/5
- https://www.secevery.com/toBugInfo?id=1876575729678598146
- https://blog.csdn.net/qq_41904294/article/details/135708887
- https://stack.chaitin.com/vuldb/detail/5d597ea5-4955-4559-ad7d-6849aac9d112
---

# 孚盟云CRM /LicMould.ashx SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/tten1Zw0vNwnKMbi9EpJ7CeYbRL6PtfOp3JQS_ojckCkcrYVZ9-TIEnNWuLKFdieUqJRwhs3ZlXP5xL6M_ecHdsc3VsRDw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：孚盟CRM
- **收录日期**：2025-07-07 18:23:30
- **PoC 状态**：Not yet public

## 描述

SQL注入漏洞是指攻击者通过在Web应用程序的输入字段中插入恶意SQL代码，从而绕过应用程序的安全措施，直接对数据库执行非法操作。这种漏洞通常发生在应用程序未对用户输入进行充分验证和过滤的情况下，使得攻击者能够获取、修改或删除数据库中的数据，甚至可能执行服务器上的任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/fumacrm-LicMould-sqli.html
- https://github.com/kk12-30/2025hvv
- https://adg.csdn.net/694cfdbb5b9f5f31781ac04d.html
- https://www.wlaqsys.com/archives/12028
- https://mrxn.net/tag/%E6%BC%8F%E6%B4%9E/page/5
- https://www.secevery.com/toBugInfo?id=1876575729678598146
- https://blog.csdn.net/qq_41904294/article/details/135708887
- https://stack.chaitin.com/vuldb/detail/5d597ea5-4955-4559-ad7d-6849aac9d112
