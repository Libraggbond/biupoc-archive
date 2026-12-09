---
title: Vacron NVR-远程命令执行
cve: ''
severity: 高危
type: 远程命令执行
vendor: ''
product: Vacron NVR
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/4sgfOyzuwmw8EaFSQgyYRPtY5knJ4XyI8IpwOJb3xuKZk756FPOGFooLuyMnulL79feAO1NT_Do
references:
- https://www.ddpoc.com/DVB-2021-695.html
---

# Vacron NVR-远程命令执行

> 数据来源：[BiuPoC](https://poc.biu.life/ti/4sgfOyzuwmw8EaFSQgyYRPtY5knJ4XyI8IpwOJb3xuKZk756FPOGFooLuyMnulL79feAO1NT_Do) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：远程命令执行
- **影响产品**：Vacron NVR
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

Vacron NVR是一个监控录像机，该系统board.cgi参数接收参数作为输入时，过滤不严格，导致任意命令执行漏洞。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-695.html
