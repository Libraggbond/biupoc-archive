---
title: 用友U8+渠道管理(高级版) sendfile 文件上传漏洞
cve: ''
severity: 严重
type: 文件上传
vendor: 用友
product: 用友U8渠道管理高级版
published: '2025-07-28 16:24:59'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/ll_QFcBfP6xJKV16gfzvGG0Otn4EKMay0psm2ou2yyuchs37d1KL37M7TxIBIvJhwrZYeBLZnYwqlSr7B2o27-Wd2BOA3YcM198i0ZERH6aGiOdTywnl
references:
- https://mrxn.net/jswz/yonyou-u8-sendfile-upload-rce.html
- https://blog.csdn.net/misu6/article/details/150452019
- https://cn-sec.com/archives/4344060.html
- https://mrxn.net/tag/%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0/page/2
- https://blog.csdn.net/misu6/category_12921115.html
---

# 用友U8+渠道管理(高级版) sendfile 文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ll_QFcBfP6xJKV16gfzvGG0Otn4EKMay0psm2ou2yyuchs37d1KL37M7TxIBIvJhwrZYeBLZnYwqlSr7B2o27-Wd2BOA3YcM198i0ZERH6aGiOdTywnl) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传
- **影响产品**：用友U8渠道管理高级版
- **收录日期**：2025-07-28 16:24:59
- **PoC 状态**：Not yet public

## 描述

文件上传漏洞发生在应用程序允许用户上传文件的功能中，如果上传功能未能正确地验证和限制上传文件的类型和内容，攻击者可能利用此漏洞上传恶意文件，如包含可执行代码的脚本文件，从而在服务器上执行任意命令，控制或破坏系统。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/yonyou-u8-sendfile-upload-rce.html
- https://blog.csdn.net/misu6/article/details/150452019
- https://cn-sec.com/archives/4344060.html
- https://mrxn.net/tag/%E6%96%87%E4%BB%B6%E4%B8%8A%E4%BC%A0/page/2
- https://blog.csdn.net/misu6/category_12921115.html
