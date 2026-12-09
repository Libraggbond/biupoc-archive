---
title: 睿贝外贸ERP /appPatchDownLoad 文件读取漏洞
cve: ''
severity: 中危
type: 文件读取
vendor: ''
product: 睿贝外贸ERP
published: '2024-11-15'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Vnu29d0aMBEX2Hbxkg-kTYeXndfUTZUKATfis6uFNqVeKG_2uS-0UYrZg_K2U0vO82ngaEIiuf0izJ-hOpT6wfyUlQqJ2G825kQSBwinxw
references: []
---

# 睿贝外贸ERP /appPatchDownLoad 文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Vnu29d0aMBEX2Hbxkg-kTYeXndfUTZUKATfis6uFNqVeKG_2uS-0UYrZg_K2U0vO82ngaEIiuf0izJ-hOpT6wfyUlQqJ2G825kQSBwinxw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：文件读取
- **影响产品**：睿贝外贸ERP
- **收录日期**：2024-11-15
- **PoC 状态**：Not yet public

## 描述

睿贝外贸ERP软件专门为中小型外贸企业打造的一款界面简洁、易用、操作人性，几乎实现零培训， 彻底颠覆其他软件漫长的实施周期。主要功能包括邮件管理、客户管理、邮营销、产品、供应商，报价、订单、出运、单证、财务、利润分析等一体化管理，以及Excel格式单据操作，单据格式随心所欲，完全满足公司现有的单据格式。&nbsp;睿贝外贸ERP appPatchDownLoad 接口处存在任意文件读取漏洞，未经身份验证攻击者可通过该漏洞读取系统重要文件（如数据库配置文件、系统配置文件）、数据库配置文件等等，导致网站处于极度不安全状态。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
