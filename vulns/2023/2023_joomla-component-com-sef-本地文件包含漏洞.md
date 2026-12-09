---
title: Joomla Component com_sef 本地文件包含漏洞
cve: ''
severity: 中危
type: 本地文件包含
vendor: joomla
product: Joomla
published: '2023-11-24'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/pio9XtzBDZOI3w4H0z8xDbvwWoX-vcoj7Y3ZfQSMZyfxN8G7VwLjkNdVi315SAavfLgJZiO4ZBuYdiAUnv5Gz7VVKoYyL6Kx11go8Q
references:
- https://www.ddpoc.com/DVB-2023-5568.html
---

# Joomla Component com_sef 本地文件包含漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/pio9XtzBDZOI3w4H0z8xDbvwWoX-vcoj7Y3ZfQSMZyfxN8G7VwLjkNdVi315SAavfLgJZiO4ZBuYdiAUnv5Gz7VVKoYyL6Kx11go8Q) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：本地文件包含
- **影响产品**：Joomla
- **收录日期**：2023-11-24
- **PoC 状态**：Not yet public

## 描述

Jvehicles 是Joomla! 的一款后台管理插件。Joomla! 的 Jvehicles (com_jvehicles)组件存在本地文件包含漏洞，允许远程攻击者通过 index.php 中的控制器参数加载任意文件

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2023-5568.html
