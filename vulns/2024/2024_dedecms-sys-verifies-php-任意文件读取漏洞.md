---
title: DeDecms sys_verifies.php 任意文件读取漏洞
cve: ''
severity: 中危
type: Dir-traversal
vendor: dedecms
product: DedeCMS
published: '2024-08-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/2-OvukoDKxEcjqN84HUynsEZGcBTyoz-_BwgWztiK2F5oPmneRJGB1OAFVTAkfW3Zfy7RgMy37boFWdThZK_XDeUm7d01iV8_KTD7A
references: []
---

# DeDecms sys_verifies.php 任意文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/2-OvukoDKxEcjqN84HUynsEZGcBTyoz-_BwgWztiK2F5oPmneRJGB1OAFVTAkfW3Zfy7RgMy37boFWdThZK_XDeUm7d01iV8_KTD7A) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：Dir-traversal
- **影响产品**：DedeCMS
- **收录日期**：2024-08-19
- **PoC 状态**：Not yet public

## 描述

DeDecms sys_verifies.php存在任意文件读取漏洞，此漏洞是由于应用程序对'filename'参数数据验证不足导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
