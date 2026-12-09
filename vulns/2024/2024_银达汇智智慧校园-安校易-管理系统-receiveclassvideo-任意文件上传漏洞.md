---
title: 银达汇智智慧校园(安校易)管理系统 ReceiveClassVideo 任意文件上传漏洞
cve: ''
severity: 严重
type: 文件上传
vendor: ''
product: 银达汇智智慧校园管理系统
published: '2024-08-13'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Q078ItinN7ZIclch14MBHqDOX5Xrx1kXtO26a75Mf9XW0P6jCjD67uhGzdc7NDwME8IwxSrLUQUuy79_cJT_TvOg1pF_I5KEGUPNT0TFE3NnlYPyRMSfAJQLLyr32ND-KZfC5ErRGqHWAggZIzHIpz_4Mc1S
references: []
---

# 银达汇智智慧校园(安校易)管理系统 ReceiveClassVideo 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Q078ItinN7ZIclch14MBHqDOX5Xrx1kXtO26a75Mf9XW0P6jCjD67uhGzdc7NDwME8IwxSrLUQUuy79_cJT_TvOg1pF_I5KEGUPNT0TFE3NnlYPyRMSfAJQLLyr32ND-KZfC5ErRGqHWAggZIzHIpz_4Mc1S) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传
- **影响产品**：银达汇智智慧校园管理系统
- **收录日期**：2024-08-13
- **PoC 状态**：Not yet public

## 描述

银达汇智智慧校园(安校易)管理系统的 ReceiveClassVideo.ashx 接口存在任意文件上传漏洞。攻击者可以通过发送特制的POST请求，利用该接口上传包含恶意代码的文件（例如ASPX文件），并在服务器上执行该文件。由于缺乏对上传文件类型和路径的有效验证，攻击者能够上传并执行任意代码，从而控制服务器或进行其他恶意操作。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
