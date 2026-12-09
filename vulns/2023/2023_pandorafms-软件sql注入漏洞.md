---
title: PandoraFMS 软件sql注入漏洞
cve: ''
severity: 高危
type: SQL注入
vendor: ''
product: PandoraFMS
published: '2023-12-12'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/TV3GoOfWj9DJdjdTWFsoROOKsubS2FLJvNvWDDalu-xdtbBee5OmVe9u2iXsNuuaySpuHwyKC3lYJzU
references:
- https://www.ddpoc.com/DVB-2023-5722.html
---

# PandoraFMS 软件sql注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/TV3GoOfWj9DJdjdTWFsoROOKsubS2FLJvNvWDDalu-xdtbBee5OmVe9u2iXsNuuaySpuHwyKC3lYJzU) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：SQL注入
- **影响产品**：PandoraFMS
- **收录日期**：2023-12-12
- **PoC 状态**：Not yet public

## 描述

PandoraFMS是美国PandoraFMS的一个应用软件。提供一个监控功能。Pandora FMS监控软件存在SQL注入漏洞，攻击者通过chartgenerator,php 来执行恶意语句，获取数据库敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2023-5722.html
