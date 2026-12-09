---
title: JeeSpringCloud uploadFile.jsp 文件上传漏洞
cve: ''
severity: 严重
type: 文件上传
vendor: ''
product: JeeSpringCloud
published: '2023-10-12'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/74J3jCdwi8cCtaiVxZ5bE17XpmZ7RxNjPfK1RqXkzoTYwlicvYHuwWjTwTYHsRf3pr3pTyvzSvWbiu8BmewhbEiU-M_b3mtSlbPx
references:
- https://gobysec.net/updates#JeeSpringCloud
---

# JeeSpringCloud uploadFile.jsp 文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/74J3jCdwi8cCtaiVxZ5bE17XpmZ7RxNjPfK1RqXkzoTYwlicvYHuwWjTwTYHsRf3pr3pTyvzSvWbiu8BmewhbEiU-M_b3mtSlbPx) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传
- **影响产品**：JeeSpringCloud
- **收录日期**：2023-10-12
- **PoC 状态**：Not yet public

## 描述

JeeSpringCloud 是一款免费开源的 Java 互联网云快速开发平台。JeeSpringCloud 访问 /static/uploadify/uploadFile.jsp 可上传任意文件，并可通过 uploadPath 参数指定文件上传路径，导致服务器被控制。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#JeeSpringCloud
