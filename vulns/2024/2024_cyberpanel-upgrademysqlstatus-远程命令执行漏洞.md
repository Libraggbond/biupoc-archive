---
title: CyberPanel upgrademysqlstatus 远程命令执行漏洞
cve: ''
severity: 严重
type: 远程命令执行
vendor: ''
product: Panel
published: '2024-10-29'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/JgLjKzgidL9gHEblDh1wNMP7NLDH8_2-0kZHiPrym4fswtSoxF2Ww2SHs18EWxwSB_1I-gnZ5m9rGfs0LFzgo9MtHjX5wO_SjuRfXjc0XZml
references: []
---

# CyberPanel upgrademysqlstatus 远程命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/JgLjKzgidL9gHEblDh1wNMP7NLDH8_2-0kZHiPrym4fswtSoxF2Ww2SHs18EWxwSB_1I-gnZ5m9rGfs0LFzgo9MtHjX5wO_SjuRfXjc0XZml) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程命令执行
- **影响产品**：Panel
- **收录日期**：2024-10-29
- **PoC 状态**：Not yet public

## 描述

该漏洞利用了 upgrademysqlstatus API 中的参数处理方式不当，允许未经认证的攻击者通过构造特殊请求将恶意命令注入到 statusfile 字段中。在缺乏充分的输入验证和过滤的情况下，攻击者的输入被直接用于系统命令的执行，最终导致远程命令执行漏洞的产生。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
