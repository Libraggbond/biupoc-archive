---
title: EVOLUCARE ECSimage命令执行漏洞
cve: ''
severity: 严重
type: 远程命令执行
vendor: ''
product: ECSimage
published: '2022-02-23'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/CqU5aFysIDjrfLBbFJ7vS2SqfBIQgKpzFoYsR72yHXYsLckEhutrRUwgRX0v8zX6hzBBAzLZ1MMQksEviICr
references:
- https://www.ddpoc.com/DVB-2022-3420.html
---

# EVOLUCARE ECSimage命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/CqU5aFysIDjrfLBbFJ7vS2SqfBIQgKpzFoYsR72yHXYsLckEhutrRUwgRX0v8zX6hzBBAzLZ1MMQksEviICr) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程命令执行
- **影响产品**：ECSimage
- **收录日期**：2022-02-23
- **PoC 状态**：Not yet public

## 描述

EVOLUCAREECSimage是一款国外使用的医疗管理系统，研究发现其new_movie.php接口中存在命令注入漏洞,攻击者可利用该漏洞获取系统敏感信息等。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2022-3420.html
