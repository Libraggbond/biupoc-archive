---
title: 用友U8 Cloud nc.bs.pub.querymodel.soap.QuerySoapServlet SQL 注入漏洞
cve: ''
severity: 高危
type: SQL注入,两高一弱2025,盲注
vendor: 用友
product: 用友U8 Cloud
published: '2025-08-08'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/WqoODQ6Ar0rb7SEko0F_rO8uPz9ob5V_hYxXnZcr72VB8__Boy0IZS7CN_s1QAYxUxSO5mQSPX20ZsO54h36pp1LQQDBAxCbVxPwVAsuyxiqAikc-fS0y5mp-QkvXFoO
references:
- https://mrxn.net/jswz/yonyou-u8cloud-QuerySoapServlet-sqli.html
- https://www.cnblogs.com/0day-li/p/19007070
- https://mrxn.net/tag/%E7%94%A8%E5%8F%8B/page/3
---

# 用友U8 Cloud nc.bs.pub.querymodel.soap.QuerySoapServlet SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/WqoODQ6Ar0rb7SEko0F_rO8uPz9ob5V_hYxXnZcr72VB8__Boy0IZS7CN_s1QAYxUxSO5mQSPX20ZsO54h36pp1LQQDBAxCbVxPwVAsuyxiqAikc-fS0y5mp-QkvXFoO) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入,两高一弱2025,盲注
- **影响产品**：用友U8 Cloud
- **收录日期**：2025-08-08
- **PoC 状态**：Not yet public

## 描述

用友U8 Cloud是一款面向成长型、创新型企业的云ERP系统，提供企业级云ERP整体解决方案。该系统在QuerySoapServlet接口处存在SQL注入漏洞，由于未对用户输入的queryid参数进行充分过滤，攻击者可通过构造恶意请求利用该漏洞。未经身份验证的远程攻击者可利用此漏洞获取数据库中的敏感信息（如管理员后台密码、用户个人信息），甚至在高权限情况下向服务器写入木马，进一步获取系统权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/yonyou-u8cloud-QuerySoapServlet-sqli.html
- https://www.cnblogs.com/0day-li/p/19007070
- https://mrxn.net/tag/%E7%94%A8%E5%8F%8B/page/3
