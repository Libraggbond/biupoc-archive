---
title: Gradio /component_server 文件读取漏洞
cve: ''
severity: 高危
type: 文件读取
vendor: gradio
product: Gradio
published: '2024-04-17'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/ZhStItUxglpYTX9dbgBfQiLJSCQ91MiYWEnP7zQc3ylRATbYtggiAU54el0DAkTOgX2_F_jmzFGguh_huivCwd4STdu5jw
references:
- https://stack.chaitin.com/vuldb/detail/a73ff4f7-1683-44a3-af89-bfb00d7bd0d3
---

# Gradio /component_server 文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ZhStItUxglpYTX9dbgBfQiLJSCQ91MiYWEnP7zQc3ylRATbYtggiAU54el0DAkTOgX2_F_jmzFGguh_huivCwd4STdu5jw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件读取
- **影响产品**：Gradio
- **收录日期**：2024-04-17
- **PoC 状态**：Not yet public

## 描述

Gradio是一个开源 Python 库，是通过友好的 Web 界面演示机器学习模型的方法。 Gradio 存在安全漏洞，该漏洞源于端点不正确地允许调用类上的任何方法，允许未经授权的本地文件读取访问，可能导致敏感信息泄露。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/a73ff4f7-1683-44a3-af89-bfb00d7bd0d3
