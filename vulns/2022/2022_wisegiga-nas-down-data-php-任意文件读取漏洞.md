---
title: WiseGiga NAS down_data.php 任意文件读取漏洞
cve: ''
severity: 高危
type: 任意文件读取
vendor: ''
product: WiseGiga NAS
published: '2022-07-08'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/mx48K37B0wIHhAdCQi6naoyxwMmj2HHKpg04FU94byer5bXuRub6qoA7d4FjXybQh1EG51oVtMGWRABhB4VJ-mvhgEau6G1P-jSr61nK
references:
- https://www.ddpoc.com/DVB-2022-3758.html
---

# WiseGiga NAS down_data.php 任意文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/mx48K37B0wIHhAdCQi6naoyxwMmj2HHKpg04FU94byer5bXuRub6qoA7d4FjXybQh1EG51oVtMGWRABhB4VJ-mvhgEau6G1P-jSr61nK) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：任意文件读取
- **影响产品**：WiseGiga NAS
- **收录日期**：2022-07-08
- **PoC 状态**：Not yet public

## 描述

WISEGIGA NAS down_data.php 存在任意文件下载漏洞，由于 /down_data.php 页面 filename参数过滤不严，导致可以读取系统敏感文件

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2022-3758.html
