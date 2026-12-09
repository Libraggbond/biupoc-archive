---
title: Gradio 路径遍历漏洞
cve: ''
severity: 高危
type: 路径遍历
vendor: gradio
product: Gradio
published: '2024-02-07'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/no4eX-q0ebin_iqZtRXtjKnJqoet_jk1T980JBgh_DNFx2LqVMSSXqnEl2Zd7Ayz4v4
references: []
---

# Gradio 路径遍历漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/no4eX-q0ebin_iqZtRXtjKnJqoet_jk1T980JBgh_DNFx2LqVMSSXqnEl2Zd7Ayz4v4) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：路径遍历
- **影响产品**：Gradio
- **收录日期**：2024-02-07
- **PoC 状态**：Not yet public

## 描述

Gradio是一个开源 Python 库，是通过友好的 Web 界面演示机器学习模型的方法。 Gradio存在路径遍历漏洞，该漏洞源于API请求中用户提供的JSON值存在漏洞，可能会远程触发本地文件包含。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
