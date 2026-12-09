---
title: grafanaplugin 命令注入漏洞
cve: ''
severity: 严重
type: 远程代码执行
vendor: ''
product: Gin
published: '2023-06-07'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/F8JqId_l3XVyvruM3xtddDw-dQiOTLUPGM1fbJXALx0tYYBD7OFMqGtMudExS516cZUTPcPkwetlefE
references:
- https://stack.chaitin.com/vuldb/detail/e83f0512-13b0-44d4-909a-93b27aa6c2e7
---

# grafanaplugin 命令注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/F8JqId_l3XVyvruM3xtddDw-dQiOTLUPGM1fbJXALx0tYYBD7OFMqGtMudExS516cZUTPcPkwetlefE) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程代码执行
- **影响产品**：Gin
- **收录日期**：2023-06-07
- **PoC 状态**：Not yet public

## 描述

grafanaplugin是用于grafana的TDengine数据源插件。 grafanaplugin 存在命令注入漏洞，攻击者利用该漏洞可以执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/e83f0512-13b0-44d4-909a-93b27aa6c2e7
