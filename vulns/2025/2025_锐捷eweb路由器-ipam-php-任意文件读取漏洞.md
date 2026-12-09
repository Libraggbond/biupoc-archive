---
title: 锐捷EWEB路由器 ipam.php 任意文件读取漏洞
cve: ''
severity: 中危
type: 任意文件读取
vendor: 锐捷
product: 锐捷EWEB路由器
published: '2025-10-16'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/PoKpxffPzehDXhm2tymMFOESu8JOgrxB7JFfuBBmTdYOD6xRdzWhzVt43tFUKaWd5ep6KQFVSitfi-Bx6g3daSEJ4PYJg1ekuJL7BEpf2qQ
references:
- https://mrxn.net/jswz/ruijieweb-ipam-fileread.html
- https://www.secevery.com/toBugInfo?id=1916340264257765378
- http://cn-sec.com/archives/4248767.html
- https://cn-sec.com/archives/3986364.html
- https://cn-sec.com/archives/3989307.html
- https://gravity.vd.wiki/list/bec/?page=2
- https://www.ruijie.com.cn/gy/xw-aqtg/87328
- https://www.cnvd.org.cn/flaw/show/CNVD-2021-08421
- https://mrxn.net/jswz/ruijieweb-check-fileread.html
- https://mrxn.net/jswz/ruijieweb-common-fileread.html
---

# 锐捷EWEB路由器 ipam.php 任意文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/PoKpxffPzehDXhm2tymMFOESu8JOgrxB7JFfuBBmTdYOD6xRdzWhzVt43tFUKaWd5ep6KQFVSitfi-Bx6g3daSEJ4PYJg1ekuJL7BEpf2qQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：任意文件读取
- **影响产品**：锐捷EWEB路由器
- **收录日期**：2025-10-16
- **PoC 状态**：Not yet public

## 描述

锐捷EWEB路由器 ipam.php接口存在任意文件读取漏洞，未经身份验证攻击者可通过该漏洞读取系统重要文件（如数据库配置文件、系统配置文件）、数据库配置文件等等，导致网站处于极度不安全状态。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/ruijieweb-ipam-fileread.html
- https://www.secevery.com/toBugInfo?id=1916340264257765378
- http://cn-sec.com/archives/4248767.html
- https://cn-sec.com/archives/3986364.html
- https://cn-sec.com/archives/3989307.html
- https://gravity.vd.wiki/list/bec/?page=2
- https://www.ruijie.com.cn/gy/xw-aqtg/87328
- https://www.cnvd.org.cn/flaw/show/CNVD-2021-08421
- https://mrxn.net/jswz/ruijieweb-check-fileread.html
- https://mrxn.net/jswz/ruijieweb-common-fileread.html
