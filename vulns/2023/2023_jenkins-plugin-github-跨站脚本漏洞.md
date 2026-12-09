---
title: Jenkins Plugin GitHub 跨站脚本漏洞
cve: ''
severity: 中危
type: XSS
vendor: jenkins
product: Jenkins
published: '2023-10-26'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Wu9OaNxMAOLGW6NLSq052HBZDl6jubKQ5QqIqfEQ7xB7gOp2sVSs8b6s5vI6AC6ytRIeP1UhA1aw-jL7t0AtB_dHhQ
references:
- https://stack.chaitin.com/vuldb/detail/3335d6aa-65c1-42b0-ac29-6b8aef3f5cb3
---

# Jenkins Plugin GitHub 跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Wu9OaNxMAOLGW6NLSq052HBZDl6jubKQ5QqIqfEQ7xB7gOp2sVSs8b6s5vI6AC6ytRIeP1UhA1aw-jL7t0AtB_dHhQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XSS
- **影响产品**：Jenkins
- **收录日期**：2023-10-26
- **PoC 状态**：Not yet public

## 描述

Jenkins和Jenkins Plugin都是Jenkins开源的产品。Jenkins是一个应用软件。一个开源自动化服务器Jenkins提供了数百个插件来支持构建，部署和自动化任何项目。Jenkins Plugin是一个应用软件。 Jenkins Plugin GitHub 1.37.3版本及之前版本存在安全漏洞，该漏洞源于在显示更改时不会转义构建页面上的 GitHub 项目 URL。攻击者利用该漏洞执行跨站脚本攻击。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/3335d6aa-65c1-42b0-ac29-6b8aef3f5cb3
