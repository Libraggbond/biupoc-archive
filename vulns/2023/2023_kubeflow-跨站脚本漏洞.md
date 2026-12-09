---
title: Kubeflow 跨站脚本漏洞
cve: ''
severity: 中危
type: XSS
vendor: ''
product: Kubeflow
published: '2023-12-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/oPBO-XHcjDaNYbknOKQsBMV1-S4sSRi5fH8u2-OpRKFwyRF1im-EoSxk1twpaRt3atLZ-LPA
references:
- https://stack.chaitin.com/vuldb/detail/f3387463-38b1-4d9d-a2e4-1203a2f7e28a
---

# Kubeflow 跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/oPBO-XHcjDaNYbknOKQsBMV1-S4sSRi5fH8u2-OpRKFwyRF1im-EoSxk1twpaRt3atLZ-LPA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XSS
- **影响产品**：Kubeflow
- **收录日期**：2023-12-14
- **PoC 状态**：Not yet public

## 描述

Kubeflow是Kubeflow开源的一个云原生平台。 Kubeflow 存在跨站脚本漏洞，攻击者利用该漏洞可以通过 cookie 盗窃、浏览器劫持来劫持账户。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/f3387463-38b1-4d9d-a2e4-1203a2f7e28a
