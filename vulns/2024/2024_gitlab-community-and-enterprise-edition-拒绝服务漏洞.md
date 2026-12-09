---
title: GitLab Community and Enterprise Edition 拒绝服务漏洞
cve: ''
severity: 高危
type: Dos
vendor: gitlab
product: GitLab
published: '2024-02-29'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/bUwDc3ytbjI-1pPw-YlE_TY_d1CEca-xIcvVsS1tT_0nM-MJL6jMasv9vH-PbZkBLMnR4Xg1ntAjDAEKb_Bl8hxI2frDHon-6J6tVLXT36CIm0g
references: []
---

# GitLab Community and Enterprise Edition 拒绝服务漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/bUwDc3ytbjI-1pPw-YlE_TY_d1CEca-xIcvVsS1tT_0nM-MJL6jMasv9vH-PbZkBLMnR4Xg1ntAjDAEKb_Bl8hxI2frDHon-6J6tVLXT36CIm0g) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：Dos
- **影响产品**：GitLab
- **收录日期**：2024-02-29
- **PoC 状态**：Not yet public

## 描述

GitLab CE/EE存在拒绝服务漏洞。此漏洞是由于preview_markdown接口对于接收的消息校验不正确导致的。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
