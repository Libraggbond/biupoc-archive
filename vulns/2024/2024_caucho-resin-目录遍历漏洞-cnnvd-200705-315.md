---
title: Caucho Resin / 目录遍历漏洞（CNNVD-200705-315）
cve: ''
severity: 高危
type: 目录遍历,两高一弱
vendor: caucho
product: Caucho Resin
published: '2024-09-20'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/MyoO8RFAso-qLbTitv8dzizdFWExjq06PPMlpMbXl3LzZIDZ1edh65ICpOp7nlbd7IsGlxDXVuREo8EGzLB1Ok13-eXdiyGuYq9ROfcEMJH8Uw
references:
- https://www.cnvd.org.cn/flaw/show/CNVD-2006-3233
- https://github.com/KeepHowling/all_freaking_nuclei_templates/blob/main/CNNVD-200705-315.yaml
- https://nvd.nist.gov/vuln/detail/CVE-2008-2650
---

# Caucho Resin / 目录遍历漏洞（CNNVD-200705-315）

> 数据来源：[BiuPoC](https://poc.biu.life/ti/MyoO8RFAso-qLbTitv8dzizdFWExjq06PPMlpMbXl3LzZIDZ1edh65ICpOp7nlbd7IsGlxDXVuREo8EGzLB1Ok13-eXdiyGuYq9ROfcEMJH8Uw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：目录遍历,两高一弱
- **影响产品**：Caucho Resin
- **收录日期**：2024-09-20
- **PoC 状态**：Not yet public

## 描述

Resin是一款由Caucho Technology开发的WEB服务器，可使用在Microsoft Windows操作系统下。&nbsp;Resin捆绑了自己的单机版Web服务器，默认下运行在8080端口上，在3.0.18和3.0.17两个版本中，其对用户请求的处理上存在漏洞，远程攻击者可以利用此漏洞遍历服务器的目录。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.cnvd.org.cn/flaw/show/CNVD-2006-3233
- https://github.com/KeepHowling/all_freaking_nuclei_templates/blob/main/CNNVD-200705-315.yaml
- https://nvd.nist.gov/vuln/detail/CVE-2008-2650
