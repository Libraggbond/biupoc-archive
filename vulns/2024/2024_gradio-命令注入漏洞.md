---
title: Gradio 命令注入漏洞
cve: ''
severity: 高危
type: 远程代码执行
vendor: gradio
product: Gradio
published: '2024-06-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/RIAyGbqj_G9hA9iT4cab8eQYYMqGjDUl8vpWFI-7rXELjmpt7zWknRaOZ-1MA2aDKGJsIQ
references: []
---

# Gradio 命令注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/RIAyGbqj_G9hA9iT4cab8eQYYMqGjDUl8vpWFI-7rXELjmpt7zWknRaOZ-1MA2aDKGJsIQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：远程代码执行
- **影响产品**：Gradio
- **收录日期**：2024-06-14
- **PoC 状态**：Not yet public

## 描述

Gradio是一个开源 Python 库，是通过友好的 Web 界面演示机器学习模型的方法。 Gradio 0.6.12及之前版本存在命令注入漏洞，该漏洞源于命令中使用的特殊元素中和不当，导致未授权修改基础仓库或机密信息泄露。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
