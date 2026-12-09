---
title: 乐知行教务系统 /ueditor/downAttach.do 路径存在任意文件读取漏洞
cve: ''
severity: 高危
type: 文件读取
vendor: ''
product: 乐知行
published: '2023-03-22'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/B7TV-TZT6l0bl5QBXvDkGGnD6n6W6-0teVKF8lw3wvoQJZnvIBby58qyeMyZzPRwQ-s74zs4LZlrCM6DS6XCSD8JCgfOKRlR9HP5tB-67LVf2vV3hAEkF6Yf-jqOKsPeSkt4dTUILf6vcsiw
references:
- http://wy.zone.ci/bug_detail.php?wybug_id=wooyun-2015-0121606
---

# 乐知行教务系统 /ueditor/downAttach.do 路径存在任意文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/B7TV-TZT6l0bl5QBXvDkGGnD6n6W6-0teVKF8lw3wvoQJZnvIBby58qyeMyZzPRwQ-s74zs4LZlrCM6DS6XCSD8JCgfOKRlR9HP5tB-67LVf2vV3hAEkF6Yf-jqOKsPeSkt4dTUILf6vcsiw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件读取
- **影响产品**：乐知行
- **收录日期**：2023-03-22
- **PoC 状态**：Not yet public

## 描述

乐知行数字化校园平台/datacenter/ueditor/downAttach.do文件url参数任意文件包含，泄露源码、数据库配置文件等等，导致网站处于极度不安全状态。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- http://wy.zone.ci/bug_detail.php?wybug_id=wooyun-2015-0121606
