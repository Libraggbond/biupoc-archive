---
title: smanga漫画阅读系统任意文件读取
cve: ''
severity: 高危
type: 任意文件读取
vendor: lkw199711
product: Smanga
published: '2023-09-08'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/ELQIylYPBjncSLNVmxluXL_sGusNiYV-FswuEL-wHMrHQsga5RKHjt4mNHX9ehe4GHrNNuVq6ZuRQ6WmY5TSuI2sFAHI
references:
- https://www.ddpoc.com/DVB-2023-5098.html
---

# smanga漫画阅读系统任意文件读取

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ELQIylYPBjncSLNVmxluXL_sGusNiYV-FswuEL-wHMrHQsga5RKHjt4mNHX9ehe4GHrNNuVq6ZuRQ6WmY5TSuI2sFAHI) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：任意文件读取
- **影响产品**：Smanga
- **收录日期**：2023-09-08
- **PoC 状态**：Not yet public

## 描述

smanga是一个漫画流媒体阅读应用。以embyplex为灵感，为解决漫画阅读需求而开发的漫画阅读器。其中get-file-flow.php页面存在任意文件读取漏洞，攻击者可以利用漏洞获取服务器指定文件内容。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2023-5098.html
