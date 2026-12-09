---
title: 深科特 LEAN MES系统 /handler/SMTLoadingMaterial.ashx SQL 注入漏洞
cve: ''
severity: 严重
type: SQL注入
vendor: 深科特
product: 深科特
published: '2025-01-17'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/AZVr49fPbvL5TWUyFQVqaK68368PzlJDviR7jlu3m1YVlXkYxws20mjCeAgm47STiOKpzxgLVmkxiDABvTAmaWzyJFxJVs3jD6cjGq7b3pXirWd4Z9oZbqOCFp67alGIsEiWijQ
references:
- https://cn-sec.com/archives/3843986.html
- https://www.ddpoc.com/DVB-2025-8693.html
- https://cn-sec.com/archives/3603427.html
- https://cn-sec.com/archives/5225191.html
- https://mrxn.net/jswz/lean-mes-SMTLoadingMaterial-sqli.html
- https://www.gm7.org/archives/99269
- https://www.gm7.org/archives/58291
- https://cn-sec.com/archives/tag/smtloadingmaterial
- https://www.cnblogs.com/AutumnLonging/p/19542536
---

# 深科特 LEAN MES系统 /handler/SMTLoadingMaterial.ashx SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/AZVr49fPbvL5TWUyFQVqaK68368PzlJDviR7jlu3m1YVlXkYxws20mjCeAgm47STiOKpzxgLVmkxiDABvTAmaWzyJFxJVs3jD6cjGq7b3pXirWd4Z9oZbqOCFp67alGIsEiWijQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入
- **影响产品**：深科特
- **收录日期**：2025-01-17
- **PoC 状态**：Not yet public

## 描述

LEAN MES系统是由深圳市深科特信息技术有限公司开发的一款应用系统，主要用于生产调度、产品跟踪、质量控制等车间管理功能。LEAN MES精益制造执行系统通过强调制造过程的信息化和透明化，帮助企业由粗放式向精益化管理模式升级。该系统/handler/SMTLoadingMaterial.ashx接口存在SQL注入漏洞，攻击者可以通过构造恶意的SQL语句，获取数据库中的敏感信息或对数据库进行未授权操作，可能导致数据泄露、篡改或系统崩溃。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cn-sec.com/archives/3843986.html
- https://www.ddpoc.com/DVB-2025-8693.html
- https://cn-sec.com/archives/3603427.html
- https://cn-sec.com/archives/5225191.html
- https://mrxn.net/jswz/lean-mes-SMTLoadingMaterial-sqli.html
- https://www.gm7.org/archives/99269
- https://www.gm7.org/archives/58291
- https://cn-sec.com/archives/tag/smtloadingmaterial
- https://www.cnblogs.com/AutumnLonging/p/19542536
