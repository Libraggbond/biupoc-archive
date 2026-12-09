---
title: 世纪信通管理系统 /theme/BlueCharm/LoginForm2.aspx SQL 注入漏洞
cve: ''
severity: 严重
type: SQL注入
vendor: ''
product: 世纪信通管理系统
published: '2024-12-20'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/XDgLub_xGcsoj8sNzD71rRqg-73B1WCpRcD3VZ4RUM1IBpmZBY6ktjan-5lRYt9jOQ6tU3KzkmXn1REaoyBgrLAVLEvTn7-tcVGT7Zef4kA6sxikbdD0bqkWS1sdIOYR9oUdx6s
references:
- https://cn-sec.com/archives/2711346.html
- https://www.ddpoc.com/DVB-2024-7024.html
- https://ddpoc.com/DVB-2024-7024.html
- https://avd.aliyun.com/detail?id=AVD-2021-901571
---

# 世纪信通管理系统 /theme/BlueCharm/LoginForm2.aspx SQL 注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/XDgLub_xGcsoj8sNzD71rRqg-73B1WCpRcD3VZ4RUM1IBpmZBY6ktjan-5lRYt9jOQ6tU3KzkmXn1REaoyBgrLAVLEvTn7-tcVGT7Zef4kA6sxikbdD0bqkWS1sdIOYR9oUdx6s) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：SQL注入
- **影响产品**：世纪信通管理系统
- **收录日期**：2024-12-20
- **PoC 状态**：Not yet public

## 描述

世纪信通管理系统的 /theme/BlueCharm/LoginForm2.aspx 接口存在SQL注入漏洞，攻击者可以通过构造恶意请求，执行任意SQL语句，可能导致敏感信息泄露或系统被控制。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cn-sec.com/archives/2711346.html
- https://www.ddpoc.com/DVB-2024-7024.html
- https://ddpoc.com/DVB-2024-7024.html
- https://avd.aliyun.com/detail?id=AVD-2021-901571
