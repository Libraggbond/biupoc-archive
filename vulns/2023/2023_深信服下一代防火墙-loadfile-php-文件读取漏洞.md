---
title: 深信服下一代防火墙 loadfile.php 文件读取漏洞
cve: ''
severity: 高危
type: 文件读取
vendor: 深信服
product: 深信服下一代防火墙
published: '2023-10-07'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/GP0YA3kPi9ZRaFBGFP2iQHJHTL367VmkjLy9dDNGEBBNkiuQX1vxksalMAh91gpMLgpOdNNABu4uBo-1zoSGQ31E1qxn4cj80EAdpWV6irSLHrJ36GQ
references:
- https://gobysec.net/updates#Sangfor
---

# 深信服下一代防火墙 loadfile.php 文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/GP0YA3kPi9ZRaFBGFP2iQHJHTL367VmkjLy9dDNGEBBNkiuQX1vxksalMAh91gpMLgpOdNNABu4uBo-1zoSGQ31E1qxn4cj80EAdpWV6irSLHrJ36GQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件读取
- **影响产品**：深信服下一代防火墙
- **收录日期**：2023-10-07
- **PoC 状态**：Not yet public

## 描述

深信服下一代防火墙是一款以应用安全需求出发而设计的下一代应用防火墙。深信服下一代防火墙在 loadfile.php 处存在文件读取漏洞，攻击者可通过该漏洞读取系统重要文件（如数据库配置文件、系统配置文件）、数据库配置文件等等，导致网站处于极度不安全状态。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#Sangfor
