---
title: 孚盟云CRM /m/Dingding/Ajax/AjaxCustomizeReport.ashx SQL 注入漏洞
cve: ''
severity: 严重
type: SQL注入,盲注
vendor: 孚盟云
product: 孚盟云CRM
published: '2025-11-21'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/nJ0gZ38P2EWozAtVrzOJl3yBMXYPkvyP-j06qI6rGrel-3D-qj4joDCzBxqZrcgrZRr5ZFxaZJT4aB0zEZfTRtIZSPyjzIGNDnhsj27-IBBH6oqGtvSaeyxefFU
references:
- https://mrxn.net/jswz/fumacrm-Dingding-AjaxCustomizeReport-sqli.html
- https://mrxn.net/jswz/fumacrm-Dingding-Ajax-AjaxCustomizeReport-sqli.html
- https://www.gm7.org/archives/33957
- https://update.nsfocusglobal.com/update/listNewipsDetail/v/rule5.6.11_v2
- https://blog.csdn.net/qq_41904294/article/details/135708887
---

# 孚盟云CRM /m/Dingding/Ajax/AjaxCustomizeReport.ashx SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/nJ0gZ38P2EWozAtVrzOJl3yBMXYPkvyP-j06qI6rGrel-3D-qj4joDCzBxqZrcgrZRr5ZFxaZJT4aB0zEZfTRtIZSPyjzIGNDnhsj27-IBBH6oqGtvSaeyxefFU) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入,盲注
- **影响产品**：孚盟云CRM
- **收录日期**：2025-11-21
- **PoC 状态**：Not yet public

## 描述

孚盟云CRM是一款由上海孚盟软件有限公司开发的外贸SaaS服务及行业解决方案。其AjaxCustomizeReport.ashx接口存在SQL注入漏洞。由于未对用户输入的MouldID参数进行有效过滤或参数化绑定，攻击者可通过构造恶意SQL语句进行注入攻击。利用该漏洞，攻击者可以获取敏感数据库信息（如管理员密码、用户个人信息），在高权限场景下甚至可以向服务器写入木马程序，进一步获取系统权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/fumacrm-Dingding-AjaxCustomizeReport-sqli.html
- https://mrxn.net/jswz/fumacrm-Dingding-Ajax-AjaxCustomizeReport-sqli.html
- https://www.gm7.org/archives/33957
- https://update.nsfocusglobal.com/update/listNewipsDetail/v/rule5.6.11_v2
- https://blog.csdn.net/qq_41904294/article/details/135708887
