---
title: Edimax 网络摄像头存在未授权访问漏洞
cve: ''
severity: 中危
type: 认证绕过/未认证
vendor: ''
product: Edimax网络摄像头
published: '2022-07-22'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/v7m8fp-v_DKGC4Aq-5lGVbHzjc-puXXCXlBhytDnRDSfo9BfGhLItKcKpVyJgOrzLQ3gmTJaRTk4ECT3kmq8jIMLIzp4bq2U5uOVIg
references:
- https://www.ddpoc.com/DVB-2022-3780.html
---

# Edimax 网络摄像头存在未授权访问漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/v7m8fp-v_DKGC4Aq-5lGVbHzjc-puXXCXlBhytDnRDSfo9BfGhLItKcKpVyJgOrzLQ3gmTJaRTk4ECT3kmq8jIMLIzp4bq2U5uOVIg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：认证绕过/未认证
- **影响产品**：Edimax网络摄像头
- **收录日期**：2022-07-22
- **PoC 状态**：Not yet public

## 描述

EDIMAX 网络摄像头web界面未授权访问，未设置登陆的情况下，可通过get方式直接查看摄像内容，泄漏用户隐私。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2022-3780.html
