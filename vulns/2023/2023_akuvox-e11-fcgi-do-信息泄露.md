---
title: Akuvox E11 /fcgi/do 信息泄露
cve: ''
severity: 中危
type: 敏感信息泄露
vendor: ''
product: Akuvox E11
published: '2023-08-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/igqUoiGYQDilQ3GIelzsDuprXpvg9uXtq07pPptFFaM-XtcDNd7TtHMHWtMr0z0dYH_Ar7TP0TNl
references: []
---

# Akuvox E11 /fcgi/do 信息泄露

> 数据来源：[BiuPoC](https://poc.biu.life/ti/igqUoiGYQDilQ3GIelzsDuprXpvg9uXtq07pPptFFaM-XtcDNd7TtHMHWtMr0z0dYH_Ar7TP0TNl) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：敏感信息泄露
- **影响产品**：Akuvox E11
- **收录日期**：2023-08-19
- **PoC 状态**：Not yet public

## 描述

Akuvox E11 存在访问控制错误漏洞，该漏洞源于无需任何用户身份验证即可访问 GetDivContent 接口divExportAutopTemplate，导致攻击者获取系统配置等敏感文件。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
