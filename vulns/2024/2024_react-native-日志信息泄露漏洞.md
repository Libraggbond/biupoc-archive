---
title: React Native 日志信息泄露漏洞
cve: ''
severity: 中危
type: 敏感信息泄露
vendor: ''
product: React
published: '2024-01-11'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/t8KciNqlgLlpdqzLU1BABfNEwlO7WGDQh4T0cBBPQSapP5q72bORnVxKUtU3RBPGtHo4eo1qKIv32Nr_EnRsMA
references: []
---

# React Native 日志信息泄露漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/t8KciNqlgLlpdqzLU1BABfNEwlO7WGDQh4T0cBBPQSapP5q72bORnVxKUtU3RBPGtHo4eo1qKIv32Nr_EnRsMA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：敏感信息泄露
- **影响产品**：React
- **收录日期**：2024-01-11
- **PoC 状态**：Not yet public

## 描述

React Native是开源的一个JavaScript框架。用于构建用户界面和本机应用程序。 react-native-mmkv v2.11.0之前版本存在日志信息泄露漏洞，该漏洞源于将敏感信息插入到了react-native-mmkv的日志文件中，导致存在日志信息泄露漏洞。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
