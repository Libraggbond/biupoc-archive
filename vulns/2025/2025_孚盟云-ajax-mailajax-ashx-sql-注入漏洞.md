---
title: 孚盟云 /Ajax/MailAjax.ashx SQL 注入漏洞
cve: ''
severity: 严重
type: SQL注入,两高一弱
vendor: 孚盟云
product: 孚盟云
published: '2025-02-24'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/uAgu-LP7cKqX3JE2aNTGSrZJNKaAke6R6YFtMMtYbYoYdNODqG0dY4QevXl_tGoApyhq1VnaidQW2OkAGgO-lvIuEYYp7g
references:
- https://github.com/hackoadmin/POC2/blob/main/%E5%AD%9A%E7%9B%9F%E4%BA%91/%E5%AD%9A%E7%9B%9F%E4%BA%91%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3MailAjax.ashx%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3527281.html
- https://www.ddpoc.com/DVB-2022-3844.html
- https://blog.csdn.net/qq_41904294/article/details/135708887
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/webapp/%E5%AD%9A%E7%9B%9F%E4%BA%91-AjaxMethod.ashx-SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.ddpoc.com/DVB-2021-3024.html
- https://cn-sec.com/archives/3251615.html
---

# 孚盟云 /Ajax/MailAjax.ashx SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/uAgu-LP7cKqX3JE2aNTGSrZJNKaAke6R6YFtMMtYbYoYdNODqG0dY4QevXl_tGoApyhq1VnaidQW2OkAGgO-lvIuEYYp7g) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入,两高一弱
- **影响产品**：孚盟云
- **收录日期**：2025-02-24
- **PoC 状态**：Not yet public

## 描述

上海孚盟软件有限公司是一家外贸SaaS服务提供商，也是专业的外贸行业解决方案专业提供商。孚盟云是一款全新的云产品，旨在帮助用户实现信息化管理，支持异地办公，降低中小企业的信息化成本。孚盟云的 /Ajax/MailAjax.ashx 接口存在SQL注入漏洞，攻击者可以通过该漏洞向数据库发送恶意SQL语句，未经身份验证即可获取数据库权限，甚至进一步获取服务器权限，造成严重的安全威胁。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/hackoadmin/POC2/blob/main/%E5%AD%9A%E7%9B%9F%E4%BA%91/%E5%AD%9A%E7%9B%9F%E4%BA%91%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3MailAjax.ashx%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://cn-sec.com/archives/3527281.html
- https://www.ddpoc.com/DVB-2022-3844.html
- https://blog.csdn.net/qq_41904294/article/details/135708887
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/webapp/%E5%AD%9A%E7%9B%9F%E4%BA%91-AjaxMethod.ashx-SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.ddpoc.com/DVB-2021-3024.html
- https://cn-sec.com/archives/3251615.html
