---
title: Drupal 7.x 远程代码执行
cve: ''
severity: 高危
type: 远程命令执行
vendor: drupal
product: Drupal
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/-nDHAPQrtly9FbNafRYaHn3z6n3-i3EBHmnuZdBax27e228OTHzW4MIoAR2LN8weYRHDtVgU
references:
- https://www.ddpoc.com/DVB-2021-203.html
---

# Drupal 7.x 远程代码执行

> 数据来源：[BiuPoC](https://poc.biu.life/ti/-nDHAPQrtly9FbNafRYaHn3z6n3-i3EBHmnuZdBax27e228OTHzW4MIoAR2LN8weYRHDtVgU) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：远程命令执行
- **影响产品**：Drupal
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

【漏洞对象】Drupal 【涉及版本】 7.58之前的Drupal，8.3.9之前的8.x，8.4.6之前的8.4.x和8.5.1之前的8.5.x 【漏洞描述】7.58之前的Drupal，8.3.9之前的8.x，8.4.6之前的8.4.x和8.5.1之前的8.5.x允许远程攻击者执行任意代码，因为这样会影响具有默认或通用模块配置的多个子系统。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-203.html
