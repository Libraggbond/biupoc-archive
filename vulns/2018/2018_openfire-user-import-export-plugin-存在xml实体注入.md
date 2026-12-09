---
title: Openfire User Import Export Plugin 存在XML实体注入
cve: ''
severity: 中危
type: XXE
vendor: openfire
product: Gin
published: '2018-05-16'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/C5T-5UbWZcLEwcN72048-JiU5yJY6VoIACkZvdIgbKadpvsHRZ5u1za0_mNzLICl-6KCyZb2BRimUoBOK7HwT-jhn4VXFdPptTyDIiAt
references: []
---

# Openfire User Import Export Plugin 存在XML实体注入

> 数据来源：[BiuPoC](https://poc.biu.life/ti/C5T-5UbWZcLEwcN72048-JiU5yJY6VoIACkZvdIgbKadpvsHRZ5u1za0_mNzLICl-6KCyZb2BRimUoBOK7HwT-jhn4VXFdPptTyDIiAt) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XXE
- **影响产品**：Gin
- **收录日期**：2018-05-16
- **PoC 状态**：Not yet public

## 描述

OpenFire是一款开源的实时协作（RTC）服务器。User Import Export Plugin是其中的一个能够通过管理控制台导入和导出Openfire用户数据的插件。 OpenFire User Import Export Plugin 2.6.0版本中存在XML外部实体注入漏洞。攻击者可通过发送特制的Web请求利用该漏洞检索任意文件或造成拒绝服务。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
