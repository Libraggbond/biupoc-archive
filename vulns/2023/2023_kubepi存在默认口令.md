---
title: kubepi存在默认口令
cve: ''
severity: 高危
type: 认证绕过/未认证
vendor: fit2cloud
product: KubePi
published: '2023-07-05'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/EEREzIoBdBk99I_IVexkGDfk5TR7S8_PuhP198wn-l2bb4oYNfKZtLA-FKBX_n8cNzeD
references:
- https://www.ddpoc.com/DVB-2023-4633.html
---

# kubepi存在默认口令

> 数据来源：[BiuPoC](https://poc.biu.life/ti/EEREzIoBdBk99I_IVexkGDfk5TR7S8_PuhP198wn-l2bb4oYNfKZtLA-FKBX_n8cNzeD) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：认证绕过/未认证
- **影响产品**：KubePi
- **收录日期**：2023-07-05
- **PoC 状态**：Not yet public

## 描述

KubePi 是一个现代化的 K8s 面板。版本<v1.6.3中存在jwt密钥硬编码导致可伪造凭证。攻击者可利用此漏洞接管k8s资产。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2023-4633.html
