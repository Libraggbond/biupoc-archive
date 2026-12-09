---
title: 浙大恩特客户资源管理系统 MailAction.entphone AppUpload 任意文件上传漏洞
cve: ''
severity: 严重
type: 文件上传
vendor: 浙大恩特
product: 浙大恩特客户资源管理系统
published: '2024-07-03'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/4Xq1XfGBl4enV2A0FFklUL9olJOGcMWHulxMitkHBfPt_ctzpFD_sIjN-JLZTyjs07plSrQolCB_zZN_qr56aHC2ER2npd4z8vHwD1kyxYNYZU_QrL1VSroFd5e4rELUp2FbSxh2ju622zCQQmi2ydJ1s8rbbA
references: []
---

# 浙大恩特客户资源管理系统 MailAction.entphone AppUpload 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/4Xq1XfGBl4enV2A0FFklUL9olJOGcMWHulxMitkHBfPt_ctzpFD_sIjN-JLZTyjs07plSrQolCB_zZN_qr56aHC2ER2npd4z8vHwD1kyxYNYZU_QrL1VSroFd5e4rELUp2FbSxh2ju622zCQQmi2ydJ1s8rbbA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传
- **影响产品**：浙大恩特客户资源管理系统
- **收录日期**：2024-07-03
- **PoC 状态**：Not yet public

## 描述

文件上传漏洞发生在应用程序允许用户上传文件的功能中，如果上传功能未能正确地验证和限制上传文件的类型和内容，攻击者可能利用此漏洞上传恶意文件，如包含可执行代码的脚本文件，从而在服务器上执行任意命令，控制或破坏系统。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
