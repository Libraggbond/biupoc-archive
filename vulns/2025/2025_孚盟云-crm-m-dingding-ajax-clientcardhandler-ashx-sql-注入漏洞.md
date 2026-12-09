---
title: 孚盟云 CRM /m/Dingding/Ajax/ClientCardHandler.ashx SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 孚盟云
product: 孚盟云CRM
published: '2025-08-22'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/-rLy34RZUNFQkf8oSsBnrI9QWSLW37lfBXwTLde0p4FqTNAD5CuiOLJYSpp4J49Zrbu7sG1aLKBnCKeJ5_4Tc15uI0ju8f0PAQg2m-r8EAgzGHhEz9muGKU1jPAC8fw
references:
- https://mrxn.net/jswz/fumacrm-ClientCardHandler-sqli.html
- https://cn-sec.com/archives/4322333.html
- https://www.ddpoc.com/DVB-2025-9848.html
- https://mrxn.net/jswz/fumacrm-Dingding-Ajax-AjaxReadMail-sqli.html
- https://cn-sec.com/archives/4587811.html
- https://blog.csdn.net/qq_41904294/article/details/135708887
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/webapp/%E5%AD%9A%E7%9B%9F%E4%BA%91-AjaxMethod.ashx-SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://mrxn.net/jswz/fumacrm-Dingding-DingHandler-sqli.html
---

# 孚盟云 CRM /m/Dingding/Ajax/ClientCardHandler.ashx SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/-rLy34RZUNFQkf8oSsBnrI9QWSLW37lfBXwTLde0p4FqTNAD5CuiOLJYSpp4J49Zrbu7sG1aLKBnCKeJ5_4Tc15uI0ju8f0PAQg2m-r8EAgzGHhEz9muGKU1jPAC8fw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：孚盟云CRM
- **收录日期**：2025-08-22
- **PoC 状态**：Not yet public

## 描述

上海孚盟软件有限公司是一家专业的外贸SaaS服务和行业解决方案提供商,其旗下产品孚盟云ClientCardHandler.ashx接口存在SQL注入漏洞。攻击者除了可以利用 SQL 注入漏洞获取数据库中的信息（例如，管理员后台密码、站点的用户个人信息）之外，甚至在高权限的情况可向服务器中写入木马，进一步获取服务器系统权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/fumacrm-ClientCardHandler-sqli.html
- https://cn-sec.com/archives/4322333.html
- https://www.ddpoc.com/DVB-2025-9848.html
- https://mrxn.net/jswz/fumacrm-Dingding-Ajax-AjaxReadMail-sqli.html
- https://cn-sec.com/archives/4587811.html
- https://blog.csdn.net/qq_41904294/article/details/135708887
- https://github.com/Threekiii/Vulnerability-Wiki/blob/master/docs-base/docs/webapp/%E5%AD%9A%E7%9B%9F%E4%BA%91-AjaxMethod.ashx-SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://mrxn.net/jswz/fumacrm-Dingding-DingHandler-sqli.html
