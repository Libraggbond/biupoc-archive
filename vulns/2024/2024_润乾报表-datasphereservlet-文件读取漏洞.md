---
title: 润乾报表 dataSphereServlet 文件读取漏洞
cve: ''
severity: 中危
type: 文件读取,HW-2024
vendor: ''
product: 润乾报表dataSphereServlet
published: '2024-07-26'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/rYQcimS23jb_iIJGqGMiB-GFxywAkY46j7-L4_BbsqatsZtbhFA6Bn2lzmv2PF9aB7uN2Rnn9bGFELM_5lXE1pTWm9CIJFj5agJs3A
references:
- https://gobysec.net/updates#Raqsoft
---

# 润乾报表 dataSphereServlet 文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/rYQcimS23jb_iIJGqGMiB-GFxywAkY46j7-L4_BbsqatsZtbhFA6Bn2lzmv2PF9aB7uN2Rnn9bGFELM_5lXE1pTWm9CIJFj5agJs3A) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：文件读取,HW-2024
- **影响产品**：润乾报表dataSphereServlet
- **收录日期**：2024-07-26
- **PoC 状态**：Not yet public

## 描述

润乾报表是一款专为企业级应用设计的纯JAVA报表工具，以其先进的企业级报表分析能力而闻名。其dataSphereServlet接口存在文件读取漏洞，未经身份认证的攻击者可以利用此漏洞读取系统内部敏感文件，获取敏感信息，使系统处于不安全的状态。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#Raqsoft
