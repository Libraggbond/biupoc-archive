---
title: Panabit iXCache后台storage.cgi存在远程命令执行漏洞
cve: ''
severity: 严重
type: 远程命令执行
vendor: ''
product: Panabit
published: '2022-05-13'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/oLXPodC1QQZep4AiwIyo1RDLgLLuNNz3TOPIjCD4eN7AbydZ0isGXh6jtXCJEHfu7UeBIcvlTpV4S4Im1O9KPm0hqSHroXkjn6KyUQJ7P7yggF2WaTm4B5g
references:
- https://www.ddpoc.com/DVB-2022-3617.html
---

# Panabit iXCache后台storage.cgi存在远程命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/oLXPodC1QQZep4AiwIyo1RDLgLLuNNz3TOPIjCD4eN7AbydZ0isGXh6jtXCJEHfu7UeBIcvlTpV4S4Im1O9KPm0hqSHroXkjn6KyUQJ7P7yggF2WaTm4B5g) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程命令执行
- **影响产品**：Panabit
- **收录日期**：2022-05-13
- **PoC 状态**：Not yet public

## 描述

iXCache缓存是基于派网公司自主研发的操作系统上研发出来的，从底层开始就做了优化，使得iXCache在稳定性、高性能上得到了保障。iXCache后台存在命令拼接漏洞，将会以Root权限执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2022-3617.html
