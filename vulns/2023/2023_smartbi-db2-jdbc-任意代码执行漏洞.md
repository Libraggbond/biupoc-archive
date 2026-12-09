---
title: Smartbi DB2 JDBC 任意代码执行漏洞
cve: ''
severity: 严重
type: 代码执行
vendor: smartbi
product: Smartbi DB2 JDBC
published: '2023-09-28'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Uw8rgXYpgAqpvfViL3X-FsDiTka3cvIE7ewGwwfMbI5XFNTnmX_QXyewbVcqmFmpuEh3vQzlM1Gbqlr_WOwS0fIfH-w
references:
- https://gobysec.net/updates#Smartbi
---

# Smartbi DB2 JDBC 任意代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Uw8rgXYpgAqpvfViL3X-FsDiTka3cvIE7ewGwwfMbI5XFNTnmX_QXyewbVcqmFmpuEh3vQzlM1Gbqlr_WOwS0fIfH-w) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：代码执行
- **影响产品**：Smartbi DB2 JDBC
- **收录日期**：2023-09-28
- **PoC 状态**：Not yet public

## 描述

Smartbi 是思迈特软件推出的商业智能BI软件，满足 BI 产品的发展阶段。思迈特软件整合了各行业的数据分析和决策支持的功能需求，满足最终用户在企业级报表、数据可视化分析、自助探索分析、数据挖掘建模、AI 智能分析等场景的大数据分析需求。Smartbi&nbsp;V7 与 V10.5.8 版本之间存在越权访问后台接口漏洞，结合 DB2&nbsp;JDBC 利用方式，绕过防御检查，可导致 JNDI 注入漏洞，执行任意代码，获取服务器权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#Smartbi
