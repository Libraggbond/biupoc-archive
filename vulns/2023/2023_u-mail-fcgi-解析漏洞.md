---
title: U-mail FCGI 解析漏洞
cve: ''
severity: 中危
type: 不安全的配置
vendor: ''
product: U-mail
published: '2023-03-27'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/VcF6CRP5PmFt18PczDHk_vPgLHIh9Ed252xdvDzZ-7PotA-cypcJfXDVi_gVZ4LFrA
references: []
---

# U-mail FCGI 解析漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/VcF6CRP5PmFt18PczDHk_vPgLHIh9Ed252xdvDzZ-7PotA-cypcJfXDVi_gVZ4LFrA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：不安全的配置
- **影响产品**：U-mail
- **收录日期**：2023-03-27
- **PoC 状态**：Not yet public

## 描述

默认安装的U-Mail使用IIS和PHP中间件，但是以fcgi模式运行的PHP配置中默认cgi.fix_pathinfo=1导致了PHP路径解析漏洞

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
