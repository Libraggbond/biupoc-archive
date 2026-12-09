---
title: OWASP ZAP Log4j 远程命令执行漏洞
cve: ''
severity: 严重
type: 远程命令执行
vendor: apache
product: OWASP ZAP
published: '2022-03-17'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/mW3a5KvNtd_-Y6kMAJzp8sG06aqf6a14Y9PJGpjj0zE-OKgYq2dOV1gCfVAlHLQVUSde-_dIizxkNofZc1a6H34WOA
references:
- https://www.ddpoc.com/DVB-2022-3493.html
---

# OWASP ZAP Log4j 远程命令执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/mW3a5KvNtd_-Y6kMAJzp8sG06aqf6a14Y9PJGpjj0zE-OKgYq2dOV1gCfVAlHLQVUSde-_dIizxkNofZc1a6H34WOA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：远程命令执行
- **影响产品**：OWASP ZAP
- **收录日期**：2022-03-17
- **PoC 状态**：Not yet public

## 描述

OWASP Zed Attack Proxy 简称 ZAP，是一个开源的安全测试工具，功能和 Burpsuite 基本一样，它们同样使用 Java语言编写,记录错误日志时使用logj，同样存在jndi注入

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2022-3493.html
