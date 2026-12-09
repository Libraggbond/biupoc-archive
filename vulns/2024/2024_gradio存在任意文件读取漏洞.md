---
title: Gradio存在任意文件读取漏洞
cve: ''
severity: 中危
type: 本地文件包含
vendor: gradio
product: Gradio
published: '2024-10-20'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/4xxpsJ9br4Po4hNvRK_Ym2CQD-wMn0icJHqmcceaT_UckDgwpSXaGB-O7nFjYb4R01pV_-0kQW0Yly5hOgAT
references: []
---

# Gradio存在任意文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/4xxpsJ9br4Po4hNvRK_Ym2CQD-wMn0icJHqmcceaT_UckDgwpSXaGB-O7nFjYb4R01pV_-0kQW0Yly5hOgAT) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：本地文件包含
- **影响产品**：Gradio
- **收录日期**：2024-10-20
- **PoC 状态**：Not yet public

## 描述

Gradio由于在UploadButton组件中不正确地验证用户提供的输入，gradient-app/gradio容易受到本地文件包含漏洞的攻击，攻击者可利用此漏洞读取任意文件信息。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
