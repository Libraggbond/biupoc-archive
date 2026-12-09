---
title: youphtube DatabaseSQL信息泄露漏洞
cve: ''
severity: 高危
type: 信息泄漏
vendor: ''
product: youphtube
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/KSysxWaKyG0o9gVV15XlyoPjbvwmSJGdd__1UVy5LQVR2QZ_xb1RtSw4wZpjZ4fk7F6KpO5cswoKdushXUO19D2B
references:
- https://www.ddpoc.com/DVB-2021-2259.html
---

# youphtube DatabaseSQL信息泄露漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/KSysxWaKyG0o9gVV15XlyoPjbvwmSJGdd__1UVy5LQVR2QZ_xb1RtSw4wZpjZ4fk7F6KpO5cswoKdushXUO19D2B) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：信息泄漏
- **影响产品**：youphtube
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

youphptube是国外比较知名的一款音频和视频管理软件。youphptube如果配置不严格，可以直接在/install路径下直接访问Database.SQL获取网站的database的信息，攻击者可以利用该漏洞导致信息泄露，从而获得可能导致进一步攻击的敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-2259.html
