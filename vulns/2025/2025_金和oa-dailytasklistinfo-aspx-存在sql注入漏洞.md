---
title: 金和OA DailyTaskListInfo.aspx 存在SQL注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: 金和
product: 金和OA
published: '2025-07-24'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/RlEbhaJDDwQKk0KC1X4DGWsD0v8QP6yaHuqbLxdQTQFRMY8OD-cxpyrKkvnX4Bih7HD3sWwrGGrbHgk6OFDRGTbuddxMHTaPXmO0rzXAaHI
references:
- https://mrxn.net/jswz/jhsoft-DailyTaskListInfo-sqli.html
- https://ddpoc.com/DVB-2025-9730.html
- https://mrxn.net/record/202507
- https://github.com/Mr-xn/Penetration_Testing_POC
- https://hardware.clicksun.cn/mis/bbs/showapp.asp?id=33001
- https://ddpoc.com/news.html
---

# 金和OA DailyTaskListInfo.aspx 存在SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/RlEbhaJDDwQKk0KC1X4DGWsD0v8QP6yaHuqbLxdQTQFRMY8OD-cxpyrKkvnX4Bih7HD3sWwrGGrbHgk6OFDRGTbuddxMHTaPXmO0rzXAaHI) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：金和OA
- **收录日期**：2025-07-24
- **PoC 状态**：Not yet public

## 描述

金和OA C6 DailyTaskListInfo.aspx 接口处存在SQL注入漏洞，攻击者除了可以利用 SQL注入漏洞获取数据库中的信息（例如，管理员后台密码、站点的用户个人信息）之外，甚至在高权限的情况可向服务器中写入木马，进一步获取服务器系统权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/jhsoft-DailyTaskListInfo-sqli.html
- https://ddpoc.com/DVB-2025-9730.html
- https://mrxn.net/record/202507
- https://github.com/Mr-xn/Penetration_Testing_POC
- https://hardware.clicksun.cn/mis/bbs/showapp.asp?id=33001
- https://ddpoc.com/news.html
