---
title: Structurizr /login 默认口令漏洞
cve: ''
severity: 高危
type: 默认口令
vendor: structurizr
product: Structurizr
published: '2026-05-29'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/1e-oZ3hlBrNJIiqSEQeHvEQvaYTitm3acI13JhG6Z2pDsrwICEJV_F2jU5_lfuGKpoBwaIAd4BC9WBektpmMug
references:
- https://docs.structurizr.com/onpremises/quickstart
- https://s4e.io/tools/structurizr-default-login-scanner
- https://github.com/runZeroInc/nuclei-templates/blob/main/http/default-logins/structurizr/structurizr-default-login.yaml
- https://docs.structurizr.com/onpremises/authentication/file
- https://docs.structurizr.com/server/authentication/fixed
---

# Structurizr /login 默认口令漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/1e-oZ3hlBrNJIiqSEQeHvEQvaYTitm3acI13JhG6Z2pDsrwICEJV_F2jU5_lfuGKpoBwaIAd4BC9WBektpmMug) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：默认口令
- **影响产品**：Structurizr
- **收录日期**：2026-05-29
- **PoC 状态**：Not yet public

## 描述

Structurizr 是一款专为 C4 模型设计的“模型即代码”工具——只需编写 Structurizr DSL，就能从单个模型生成多个软件架构图。Structurizr存在管理员账户 structurizr/password。攻击者可通过默认口令漏洞控制整个平台，使用管理员权限操作核心的功能。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://docs.structurizr.com/onpremises/quickstart
- https://s4e.io/tools/structurizr-default-login-scanner
- https://github.com/runZeroInc/nuclei-templates/blob/main/http/default-logins/structurizr/structurizr-default-login.yaml
- https://docs.structurizr.com/onpremises/authentication/file
- https://docs.structurizr.com/server/authentication/fixed
