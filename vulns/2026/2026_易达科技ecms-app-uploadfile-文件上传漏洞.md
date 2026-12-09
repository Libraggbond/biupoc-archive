---
title: 易达科技ECMS /app/uploadFile 文件上传漏洞
cve: ''
severity: 严重
type: 文件上传
vendor: ''
product: 易达科技ECMS
published: '2026-05-22'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Qp3jc9-fc-07zLEusVGx3vwTLRXcozZR2Xjf-zk-bm51uxa4h8F-g8A1vYV0FkX5iqnXB7DUfnyPv4ueXRrKoWrRApcrRFxH3vGcywUT
references:
- https://stack.chaitin.com/vuldb/detail/40a85ecf-6a75-4e65-b207-3a3fe1d13ef4
---

# 易达科技ECMS /app/uploadFile 文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Qp3jc9-fc-07zLEusVGx3vwTLRXcozZR2Xjf-zk-bm51uxa4h8F-g8A1vYV0FkX5iqnXB7DUfnyPv4ueXRrKoWrRApcrRFxH3vGcywUT) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传
- **影响产品**：易达科技ECMS
- **收录日期**：2026-05-22
- **PoC 状态**：Not yet public

## 描述

易达科技ECMS是由易达科技推出的一款企业内容管理系统，提供内容管理、文档管理、工作流程管理等功能，广泛应用于政府、企业、教育、医疗等行业的网站建设和内容管理场景。该系统采用Java EE架构，支持多站点管理、模板定制、权限控制等核心功能。易达科技ECMS的 /app/uploadFile 接口存在文件上传漏洞，攻击者可通过构造恶意jsp文件上传到服务器，获取服务器系统权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://stack.chaitin.com/vuldb/detail/40a85ecf-6a75-4e65-b207-3a3fe1d13ef4
