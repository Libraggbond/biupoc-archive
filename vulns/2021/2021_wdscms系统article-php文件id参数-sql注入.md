---
title: wdscms系统article.php文件ID参数-SQL注入
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: wdscms系统
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/iVqq5KDxnqOwA-C5e6-knCNTKq3N7Dk0gZOaGNeb2hmt4jmL9m-_0yF0GDdsx3ljByZcwSRDrLrP7V3Y6uHTbP9Up7c5cJS5KhI
references:
- https://www.ddpoc.com/DVB-2021-1639.html
---

# wdscms系统article.php文件ID参数-SQL注入

> 数据来源：[BiuPoC](https://poc.biu.life/ti/iVqq5KDxnqOwA-C5e6-knCNTKq3N7Dk0gZOaGNeb2hmt4jmL9m-_0yF0GDdsx3ljByZcwSRDrLrP7V3Y6uHTbP9Up7c5cJS5KhI) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：wdscms系统
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

【漏洞对象】wdscms内容管理系统 【漏洞描述】wdscms内容管理系统的/wds_news/article.php文件ID参数存在sql注入，可造成信息数据泄露，攻击者可利用该漏洞执行SQL指令，甚至入侵服务器。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-1639.html
