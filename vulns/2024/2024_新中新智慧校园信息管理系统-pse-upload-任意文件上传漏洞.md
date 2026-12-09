---
title: 新中新智慧校园信息管理系统 /PSE/Upload 任意文件上传漏洞
cve: ''
severity: 严重
type: 文件上传
vendor: ''
product: 新中新智慧校园信息管理系统
published: '2024-07-15'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/UYPavgICf_STZZ8Xj79GfpMQT1Yh6OLty0E1lsw1EpF_ECduU9-AdPfBZ8dit5gppUw0jM4hY4g-bCZFrc1cW4Kd94p2ctDksIsQI3hjlI5L1nbGCyAsWT-eAILq_LvIMC7HLQ1wOg
references: []
---

# 新中新智慧校园信息管理系统 /PSE/Upload 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/UYPavgICf_STZZ8Xj79GfpMQT1Yh6OLty0E1lsw1EpF_ECduU9-AdPfBZ8dit5gppUw0jM4hY4g-bCZFrc1cW4Kd94p2ctDksIsQI3hjlI5L1nbGCyAsWT-eAILq_LvIMC7HLQ1wOg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传
- **影响产品**：新中新智慧校园信息管理系统
- **收录日期**：2024-07-15
- **PoC 状态**：Not yet public

## 描述

文件上传漏洞发生在应用程序允许用户上传文件的功能中，如果上传功能未能正确地验证和限制上传文件的类型和内容，攻击者可能利用此漏洞上传恶意文件，如包含可执行代码的脚本文件，从而在服务器上执行任意命令，控制或破坏系统。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
