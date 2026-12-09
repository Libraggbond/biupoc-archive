---
title: Jenkins agent connections 任意文件读取漏洞
cve: ''
severity: 中危
type: 文件读取
vendor: jenkins
product: Jenkins
published: '2024-08-09'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/aa97L7WgIdBrNmYBNbEDXwG55fo0vG-vXei1aI0BXwx3AW1Srl_SrvVGzUvNjsOXP7unzPFSA7EkU9AVGP5AT9wnU3HxYpcm31uT
references: []
---

# Jenkins agent connections 任意文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/aa97L7WgIdBrNmYBNbEDXwG55fo0vG-vXei1aI0BXwx3AW1Srl_SrvVGzUvNjsOXP7unzPFSA7EkU9AVGP5AT9wnU3HxYpcm31uT) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：文件读取
- **影响产品**：Jenkins
- **收录日期**：2024-08-09
- **PoC 状态**：Not yet public

## 描述

Jenkins是基于Java开发的一种持续集成工具，Jenkins Agent是Jenkins自动化架构中的组件，Jenkins 可以通过部署在服务器等上的agent执行构建和部署任务。由于 ClassLoaderProxy#fetchJar 方法未对 agent 端的请求路径进行限制，具有Agent/Connect权限的攻击者可通过 Channel#preloadJar Api读取控制端上任意文件(包括配置文件、密码等)，进一步利用可能导致攻击者通过读取敏感数据接管后台，进而在目标服务器远程执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
