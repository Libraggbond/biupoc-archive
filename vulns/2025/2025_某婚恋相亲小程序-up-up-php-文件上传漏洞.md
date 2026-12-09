---
title: 某婚恋相亲小程序 /up/up.php 文件上传漏洞
cve: ''
severity: 严重
type: 文件上传
vendor: ''
product: 某婚恋相亲小程序
published: '2025-02-08'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/kO8CvXLtD6fBgerbSWPzIdx9Rx-miAiU3gU4sezFdhGevk4fR2iJGHHjQ2uTHEecOP883NMNM1Xr8FkoYGjfxSkfxWpJZPjvur0vvT_XEfE0
references:
- https://cn-sec.com/archives/3363348.html
---

# 某婚恋相亲小程序 /up/up.php 文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/kO8CvXLtD6fBgerbSWPzIdx9Rx-miAiU3gU4sezFdhGevk4fR2iJGHHjQ2uTHEecOP883NMNM1Xr8FkoYGjfxSkfxWpJZPjvur0vvT_XEfE0) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传
- **影响产品**：某婚恋相亲小程序
- **收录日期**：2025-02-08
- **PoC 状态**：Not yet public

## 描述

某婚恋相亲小程序是一款用于婚恋交友的在线小程序，提供用户匹配、聊天等功能。该程序的 /up/up.php 接口存在文件上传漏洞，攻击者可以通过向该接口发送特制的POST请求，将任意内容写入服务器指定路径的文件中。利用该漏洞，攻击者可以上传恶意脚本文件，从而实现远程代码执行，可能导致敏感信息泄露、服务器被完全控制等严重后果。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://cn-sec.com/archives/3363348.html
