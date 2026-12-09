---
title: Auto-GPT 代码注入漏洞
cve: ''
severity: 高危
type: 远程代码执行
vendor: ''
product: Auto-GPT
published: '2023-07-17'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/MoLOQf3swQ-WPJycuNuoGpFlOVbuoZh0SpLU5PZeggP58T5psut7-qMtYsF8tJaE1b0frS-f
references: []
---

# Auto-GPT 代码注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/MoLOQf3swQ-WPJycuNuoGpFlOVbuoZh0SpLU5PZeggP58T5psut7-qMtYsF8tJaE1b0frS-f) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：远程代码执行
- **影响产品**：Auto-GPT
- **收录日期**：2023-07-17
- **PoC 状态**：Not yet public

## 描述

Auto-GPT是Significant Gravitas开源的一个人工智能软件代理程序。 Auto-GPT 0.4.3之前版本存在代码注入漏洞，该漏洞源于位于存储库根目录中的 docker-compose.yml 文件将自身安装到 docker 容器中，且没有写保护，如果通过和命令执行恶意自定义 python 代码，它可以覆盖 docker-compose.yml 文件并在下次 Auto-GPT 启动时来获得对主机系统的控制。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
