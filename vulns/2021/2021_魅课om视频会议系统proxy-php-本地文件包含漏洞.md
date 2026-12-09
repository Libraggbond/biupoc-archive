---
title: 魅课OM视频会议系统proxy.php-本地文件包含漏洞
cve: ''
severity: 中危
type: 本地文件包含
vendor: ''
product: OM视频会议系统
published: '2021-01-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/nylUr5BT2lsSS1h77X6kNhHsPllww5TXTRWuLtclhcSHCBdQo3zweLNDIEFxRLJagM0D4PCauK16Gjot8UlBReUpDG7jOQS2TUdV63tWWJ7hg5OpaZEF
references:
- https://www.ddpoc.com/DVB-2021-462.html
---

# 魅课OM视频会议系统proxy.php-本地文件包含漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/nylUr5BT2lsSS1h77X6kNhHsPllww5TXTRWuLtclhcSHCBdQo3zweLNDIEFxRLJagM0D4PCauK16Gjot8UlBReUpDG7jOQS2TUdV63tWWJ7hg5OpaZEF) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：本地文件包含
- **影响产品**：OM视频会议系统
- **收录日期**：2021-01-19
- **PoC 状态**：Not yet public

## 描述

【漏洞对象】魅课OM视频会议系统 【漏洞描述】 魅课OM视频会议系统/admin/do/proxy.php文件中的target参数存在本地文件包含漏洞，可配合目录遍历漏洞读取任意文件，如系统配置等敏感文件，甚至可能导致系统沦陷。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2021-462.html
