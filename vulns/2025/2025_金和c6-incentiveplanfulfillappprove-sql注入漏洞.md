---
title: 金和C6 IncentivePlanFulfillAppprove sql注入漏洞
cve: ''
severity: 中危
type: SQL注入
vendor: 金和
product: 金和C6
published: '2025-02-24'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/oTNkGER9R5yyiflyZeKMUiG9vwJNBmeDFJB1XPSbs5XHSERLezXqDGr56OW_KMZ7khXa0xOlzAqbpHjbvhdsqYqfg8hHdUA7hCrzlP2P
references:
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E9%87%91%E5%92%8COA/%E9%87%91%E5%92%8COA-C6%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3IncentivePlanFulfillAppprove.aspx%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.cnblogs.com/0neOr2eR0/p/18733376
- https://mrxn.net/jswz/jhsoft-IncentivePlan-httpOID-sqli.html
- https://ddpoc.com/DVB-2025-8855.html
- https://cn-sec.com/archives/3807575.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E9%87%91%E5%92%8COA/%E9%87%91%E5%92%8COA-C6-IncentivePlanFulfill.aspx%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
---

# 金和C6 IncentivePlanFulfillAppprove sql注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/oTNkGER9R5yyiflyZeKMUiG9vwJNBmeDFJB1XPSbs5XHSERLezXqDGr56OW_KMZ7khXa0xOlzAqbpHjbvhdsqYqfg8hHdUA7hCrzlP2P) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：SQL注入
- **影响产品**：金和C6
- **收录日期**：2025-02-24
- **PoC 状态**：Not yet public

## 描述

金和oa协同管理平台（又称金和C6协调管理平台）,金和C6 在/IncentivePlanFulfillAppprove接口存在SQL注入漏洞，未经身份验证的恶意攻击者利用 SQL注入漏洞获取数据库中的信息（例如管理员后台密码、站点用户个人信息）之外，攻击者甚至可以在高权限下向服务器写入命令，进一步获取服务器系统权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E9%87%91%E5%92%8COA/%E9%87%91%E5%92%8COA-C6%E7%B3%BB%E7%BB%9F%E6%8E%A5%E5%8F%A3IncentivePlanFulfillAppprove.aspx%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
- https://www.cnblogs.com/0neOr2eR0/p/18733376
- https://mrxn.net/jswz/jhsoft-IncentivePlan-httpOID-sqli.html
- https://ddpoc.com/DVB-2025-8855.html
- https://cn-sec.com/archives/3807575.html
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E9%87%91%E5%92%8COA/%E9%87%91%E5%92%8COA-C6-IncentivePlanFulfill.aspx%E5%AD%98%E5%9C%A8SQL%E6%B3%A8%E5%85%A5%E6%BC%8F%E6%B4%9E.md
