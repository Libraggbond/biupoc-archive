---
title: Schneider Electric SpaceLogic AS-P 日志信息泄露漏洞
cve: ''
severity: 中危
type: 敏感信息泄露
vendor: ''
product: ELOG
published: '2024-06-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/E3K8Mxxzn5WZP_dSwzQyRhwlgqdWwkJh3TfnzIvdVZSIgiKyHyG87aiydV1kaQ9y2AsBUp2vHP4hUuclOq1lGO0cZJNXmW28uPTGvtIdimFc_D34
references: []
---

# Schneider Electric SpaceLogic AS-P 日志信息泄露漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/E3K8Mxxzn5WZP_dSwzQyRhwlgqdWwkJh3TfnzIvdVZSIgiKyHyG87aiydV1kaQ9y2AsBUp2vHP4hUuclOq1lGO0cZJNXmW28uPTGvtIdimFc_D34) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：敏感信息泄露
- **影响产品**：ELOG
- **收录日期**：2024-06-14
- **PoC 状态**：Not yet public

## 描述

Schneider Electric SpaceLogic AS-P是法国施耐德电气（Schneider Electric）公司的一个自动化服务器。 SpaceLogic AS-P V5.0.3及之前版本和SpaceLogic AS-B V5.0.3及之前版本存在日志信息泄露漏洞，该漏洞源于存在将敏感信息插入日志文件漏洞，当攻击者可以访问控制器日志时，该漏洞可能导致SNMP凭据暴露。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
