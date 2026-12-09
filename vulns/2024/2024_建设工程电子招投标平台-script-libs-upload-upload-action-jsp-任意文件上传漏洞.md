---
title: 建设工程电子招投标平台 /script/libs/upload/upload_action.jsp 任意文件上传漏洞
cve: ''
severity: 严重
type: 文件上传
vendor: ''
product: 建设工程电子招投标平台
published: '2024-10-11'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/vaIci5iGGuMWozQ__rrwlB9TV-085z9rAQR-bP6LFVQfa9iC-8eenylBZ-I3MQDZaUGCyTMTG5c8bbhXXErA5o5sTJAkST7l3wnkiLKZL9bqBB5vPvwx5AxpN97ObT7eHCt_Lm8Pir7Ot6Luf9izso2NNpkR-AsX
references:
- https://stack.chaitin.com/vuldb/detail/6403dcec-3e23-41c6-a55d-0da49c7b31e5
---

# 建设工程电子招投标平台 /script/libs/upload/upload_action.jsp 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/vaIci5iGGuMWozQ__rrwlB9TV-085z9rAQR-bP6LFVQfa9iC-8eenylBZ-I3MQDZaUGCyTMTG5c8bbhXXErA5o5sTJAkST7l3wnkiLKZL9bqBB5vPvwx5AxpN97ObT7eHCt_Lm8Pir7Ot6Luf9izso2NNpkR-AsX) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传
- **影响产品**：建设工程电子招投标平台
- **收录日期**：2024-10-11
- **PoC 状态**：Not yet public

## 描述

文件上传漏洞发生在应用程序允许用户上传文件的功能中，如果上传功能未能正确地验证和限制上传文件的类型和内容，攻击者可能利用此漏洞上传恶意文件，如包含可执行代码的脚本文件，从而在服务器上执行任意命令，控制或破坏系统。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/6403dcec-3e23-41c6-a55d-0da49c7b31e5
