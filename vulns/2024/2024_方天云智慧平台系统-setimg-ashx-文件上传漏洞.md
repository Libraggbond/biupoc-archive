---
title: 方天云智慧平台系统 setImg.ashx 文件上传漏洞
cve: ''
severity: 严重
type: 文件上传
vendor: ''
product: 方天云智慧平台系统
published: '2024-08-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/cP4cuy6bdqwe1oivDYSklPEr76-XrS7Fmjr4ZcCCJWFXv6X0FNDpSwJ8q5VPzx6w9-RswLT6mEvAO9DGSh79LqA3ANgHDS-YTkb9X007-NAnfihmoA
references: []
---

# 方天云智慧平台系统 setImg.ashx 文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/cP4cuy6bdqwe1oivDYSklPEr76-XrS7Fmjr4ZcCCJWFXv6X0FNDpSwJ8q5VPzx6w9-RswLT6mEvAO9DGSh79LqA3ANgHDS-YTkb9X007-NAnfihmoA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传
- **影响产品**：方天云智慧平台系统
- **收录日期**：2024-08-14
- **PoC 状态**：Not yet public

## 描述

方天云智慧平台系统中的 setImg.ashx 接口存在任意文件上传漏洞。攻击者可以通过发送特制的POST请求，利用该接口上传包含恶意代码的文件（例如ASPX文件），并在服务器上执行该文件。由于缺乏对上传文件类型和路径的有效验证，攻击者能够上传并执行任意代码，从而控制服务器或进行其他恶意操作。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
