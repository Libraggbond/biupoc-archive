---
title: 百易云资产管理运营系统 /adminx/project.save.php SQL 注入漏洞
cve: ''
severity: 严重
type: SQL注入
vendor: 百易
product: 百易云资产管理运营系统
published: '2025-11-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/f0jO4HOK9iLjvEg44DYPF9hVP-ERo45reicgN-m71q5Mh8y6YWl_diRxHgd3l_kv_-7Yp6uXaXoLImisfBdrWa31rnoDSwI0eb_0pXgMFsx5GJGhajlHJ8D9EwlYXwvZTlt2_Myv
references:
- https://www.wlaqsys.com/archives/12335
- https://www.wlaqsys.com/page/3
- https://www.wlaqsys.com/web2-2
- https://blog.csdn.net/m0_47398713/article/details/150598874
---

# 百易云资产管理运营系统 /adminx/project.save.php SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/f0jO4HOK9iLjvEg44DYPF9hVP-ERo45reicgN-m71q5Mh8y6YWl_diRxHgd3l_kv_-7Yp6uXaXoLImisfBdrWa31rnoDSwI0eb_0pXgMFsx5GJGhajlHJ8D9EwlYXwvZTlt2_Myv) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入
- **影响产品**：百易云资产管理运营系统
- **收录日期**：2025-11-14
- **PoC 状态**：Not yet public

## 描述

百易云资产管理运营系统存在SQL注入漏洞，攻击者可以通过向{{{backquote}}}/adminx/project.save.php{{{backquote}}}接口发送特制的SQL语句，利用该漏洞执行恶意的数据库查询操作，从而可能导致敏感数据泄露或数据库被破坏。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.wlaqsys.com/archives/12335
- https://www.wlaqsys.com/page/3
- https://www.wlaqsys.com/web2-2
- https://blog.csdn.net/m0_47398713/article/details/150598874
