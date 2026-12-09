---
title: sangfor EDR RCE漏洞
cve: ''
severity: 高危
type: 远程命令执行
vendor: 深信服
product: sangforEDR
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/98U_AVYFLcgSD_zhttO4Ylh8qkVY-fnF5gcjzpqd4rGPni4KLY7I2V2rAPEJ
references:
- https://www.ddpoc.com/DVB-2021-2142.html
---

# sangfor EDR RCE漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/98U_AVYFLcgSD_zhttO4Ylh8qkVY-fnF5gcjzpqd4rGPni4KLY7I2V2rAPEJ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：远程命令执行
- **影响产品**：sangforEDR
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

dev_linkage_launch.php为设备联动的新入口点主要是将联动的接口构造成业务统一处理的接口，通过php弱类型语言特性绕过check_access_token的权限校验，然后执行系统命令。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-2142.html
