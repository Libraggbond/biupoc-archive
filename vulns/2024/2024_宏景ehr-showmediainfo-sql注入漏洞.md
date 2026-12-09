---
title: 宏景eHR showmediainfo SQL注入漏洞
cve: ''
severity: 中危
type: SQL注入
vendor: 宏景
product: 宏景eHR
published: '2024-04-04'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/zTgali2fWYCgZZ3RH51nmPACDRXmrHGhLyXtl6ac41VL8iIcw8_GAqSABBq66Q1fQOJVS3zdgi3wDvQ6JpKq4o3e
references:
- https://www.ddpoc.com/DVB-2024-6622.html
---

# 宏景eHR showmediainfo SQL注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/zTgali2fWYCgZZ3RH51nmPACDRXmrHGhLyXtl6ac41VL8iIcw8_GAqSABBq66Q1fQOJVS3zdgi3wDvQ6JpKq4o3e) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：SQL注入
- **影响产品**：宏景eHR
- **收录日期**：2024-04-04
- **PoC 状态**：Not yet public

## 描述

宏景eHR showmediainfo 接口处存在SQL注入漏洞，未经过身份认证的远程攻击者可利用此漏洞执行任意SQL指令，从而窃取数据库敏感信息

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2024-6622.html
