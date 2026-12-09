---
title: 方正全媒体采编系统 /newsedit/newsedit/userSearch/getUser.do 权限绕过漏洞
cve: ''
severity: 高危
type: 权限绕过,HW-2025
vendor: 方正
product: 方正全媒体采编系统
published: '2025-07-22'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/ZOAnI8v8UO7pVc9psKZNrIcslPX9tgNeuRb2KmeG5jId-Z7nrXok6Ku0HLzZ_KyS2NFS-ZAWLQnnuqFQXLx-OBhyKqxcXMAYC1QvTcPyJnxYK5EKfA7gjcREu9rDdx2xxUKeJo3ziTQhIw
references:
- https://nosec.org/m/share/5902.html
---

# 方正全媒体采编系统 /newsedit/newsedit/userSearch/getUser.do 权限绕过漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/ZOAnI8v8UO7pVc9psKZNrIcslPX9tgNeuRb2KmeG5jId-Z7nrXok6Ku0HLzZ_KyS2NFS-ZAWLQnnuqFQXLx-OBhyKqxcXMAYC1QvTcPyJnxYK5EKfA7gjcREu9rDdx2xxUKeJo3ziTQhIw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：权限绕过,HW-2025
- **影响产品**：方正全媒体采编系统
- **收录日期**：2025-07-22
- **PoC 状态**：Not yet public

## 描述

方正全媒体报道指挥平台是一款用于新闻采编和管理的全媒体解决方案，支持多种媒体形式的采编、发布和管理。系统中的 /newsedit/newsedit/clue/BadClue.jsp 接口存在权限绕过漏洞，攻击者可以通过该漏洞绕过身份验证，直接访问敏感功能或数据，可能导致信息泄露或系统被非法操作。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nosec.org/m/share/5902.html
