---
title: android ArrayIndexOutOfBoundsException异常情况 拒绝服务漏洞
cve: ''
severity: 中危
type: 未授权访问
vendor: ''
product: Android
published: '2009-10-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/dJap6C39d6C5Rfu6iz1wnSXr4SkcqYyUXqs_qap1YdA4BqNW64MQ5JeQkZbUyMFP3J1tX4AKkiVtIdqMEpZlJKSOYvQqLuW7lpzww5tDsjQGXJBY05HF08hhBotsefjv
references:
- https://stack.chaitin.com/vuldb/detail/59646138-26c4-4e2a-b9fc-327488afe9f3
---

# android ArrayIndexOutOfBoundsException异常情况 拒绝服务漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/dJap6C39d6C5Rfu6iz1wnSXr4SkcqYyUXqs_qap1YdA4BqNW64MQ5JeQkZbUyMFP3J1tX4AKkiVtIdqMEpZlJKSOYvQqLuW7lpzww5tDsjQGXJBY05HF08hhBotsefjv) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：未授权访问
- **影响产品**：Android
- **收录日期**：2009-10-14
- **PoC 状态**：Not yet public

## 描述

Android 1.5 CRBxx的com.android.phone过程允许远程攻击者可以借助一个包含畸形WAP Push信息的SMS信息，该信息会触发一个ArrayIndexOutOfBoundsException异常情况,造成拒绝服务(应用程序重启和网络连接中断)。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/59646138-26c4-4e2a-b9fc-327488afe9f3
