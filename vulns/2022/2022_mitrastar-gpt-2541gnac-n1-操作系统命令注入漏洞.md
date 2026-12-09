---
title: Mitrastar GPT-2541GNAC-N1 操作系统命令注入漏洞
cve: ''
severity: 高危
type: 未授权访问
vendor: ''
product: Mitrastar GPT-2541GNAC-N1
published: '2022-05-05'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/M9D6_1y9sQm12vERMHeCXblr5eU-vZYHHnU0WWfG3zTJ1ZewuNYeITDagK7FQ3vul-DzicYsRH17vukg6foLpNt9unohGSFVoTDLxMhOsHZiW9A
references: []
---

# Mitrastar GPT-2541GNAC-N1 操作系统命令注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/M9D6_1y9sQm12vERMHeCXblr5eU-vZYHHnU0WWfG3zTJ1ZewuNYeITDagK7FQ3vul-DzicYsRH17vukg6foLpNt9unohGSFVoTDLxMhOsHZiW9A) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：未授权访问
- **影响产品**：Mitrastar GPT-2541GNAC-N1
- **收录日期**：2022-05-05
- **PoC 状态**：Not yet public

## 描述

Mitrastar GPT-2541GNAC-N1是一款路由器。 Mitrastar GPT-2541GNAC-N1 (HGU) 100VNZ0b33 固件版本存在操作系统命令注入漏洞，该漏洞源于参数“path”的清理不正确。远程验证攻击者利用此漏洞可通过执行命令“deviceinfo show file &&/bin/bash”来获得 root 访问权限

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
