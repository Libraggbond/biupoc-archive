---
title: 启莱OA系统无需登录-SQL注入
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: 启莱OA
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/KGclFeW5xWGFyqziUT6gai9klyAxVH9eEmOkYvcrK6kFWu8CvL3LXusK2Ik_otMjndDxXG0lHZ9GtcWuJANM
references:
- https://www.ddpoc.com/DVB-2021-1379.html
---

# 启莱OA系统无需登录-SQL注入

> 数据来源：[BiuPoC](https://poc.biu.life/ti/KGclFeW5xWGFyqziUT6gai9klyAxVH9eEmOkYvcrK6kFWu8CvL3LXusK2Ik_otMjndDxXG0lHZ9GtcWuJANM) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：启莱OA
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

【漏洞对象】启莱OA系统 【漏洞描述】 &lt;p&gt;黑客可以直接执行SQL语句,可能获取数据，修改数据，删除数据等。甚至控制服务器&lt;/p&gt;&lt;div&gt;被SQL注入后可能导致以下后果：&lt;br /&gt; 1.网页被篡改&lt;br /&gt; 2.数据被篡改&lt;/div&gt;&lt;div&gt;3. 核心数据被窃取&lt;br /&gt; 4. 数据库所在服务器被攻击变成傀儡主机&lt;/div&gt;

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-1379.html
