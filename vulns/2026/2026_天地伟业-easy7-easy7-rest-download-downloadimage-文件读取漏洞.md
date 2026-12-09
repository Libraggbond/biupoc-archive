---
title: 天地伟业 Easy7 /Easy7/rest/downLoad/downLoadImage 文件读取漏洞
cve: ''
severity: 高危
type: 文件读取
vendor: 天地伟业
product: 天地伟业Easy7
published: '2026-06-18'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/f_93peT-s8s9hJ9cy6lXIeLIc_SAIPzOgccJaZGEHRN3MlvJKNwCGuJ-vmsh6CnuIg4QN0b3874F3vFtlvBb0sCz6YHp95EldXJvbTI0QY0ciq4fBhYI9A
references:
- https://gobysec.net/updates#
---

# 天地伟业 Easy7 /Easy7/rest/downLoad/downLoadImage 文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/f_93peT-s8s9hJ9cy6lXIeLIc_SAIPzOgccJaZGEHRN3MlvJKNwCGuJ-vmsh6CnuIg4QN0b3874F3vFtlvBb0sCz6YHp95EldXJvbTI0QY0ciq4fBhYI9A) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件读取
- **影响产品**：天地伟业Easy7
- **收录日期**：2026-06-18
- **PoC 状态**：Not yet public

## 描述

天地伟业 Easy7 是天地伟业公司推出的一款综合监控管理平台，广泛应用于视频监控、门禁管理、报警管理、数据存储等核心业务场景。该产品采用 C/S 架构设计，支持大规模视频流处理、智能分析、云端存储等关键功能，是安防行业数字化管理的重要组成部分。天地伟业 Easy7 /Easy7/rest/downLoad/downLoadImage 接口存在文件读取漏洞，攻击者可利用 urlPath 参数读取服务器任意文件，获取敏感信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#
