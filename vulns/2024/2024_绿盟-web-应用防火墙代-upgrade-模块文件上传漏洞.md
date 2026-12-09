---
title: 绿盟 Web 应用防火墙代 upgrade 模块文件上传漏洞
cve: ''
severity: 严重
type: 文件上传
vendor: 绿盟
product: 绿盟Web应用防火墙
published: '2024-02-22'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/YHCdxk28RwyCTgD6rYTwNLh-jaKrKH-oAVQIZS62wpJ6-KG4iosOmRWL_VyVB62QsUFOM7l-ly87LsaP8pqDvq_8QMaDvUc4fQRV_9bge2taviWeJzNApeo
references:
- https://gobysec.net/updates#NSFOCUS
---

# 绿盟 Web 应用防火墙代 upgrade 模块文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/YHCdxk28RwyCTgD6rYTwNLh-jaKrKH-oAVQIZS62wpJ6-KG4iosOmRWL_VyVB62QsUFOM7l-ly87LsaP8pqDvq_8QMaDvUc4fQRV_9bge2taviWeJzNApeo) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传
- **影响产品**：绿盟Web应用防火墙
- **收录日期**：2024-02-22
- **PoC 状态**：Not yet public

## 描述

绿盟 Web 应用防火墙（NSFOCUS WAF），提供静态规则、动态语法语义分析为一体的智慧防护模型，保障网站应用免受已知、未知攻击；基于用户视角，提供本地、云端统一管理方案；开放产品全API化能力，灵活对接各种安全平台，解决不同规模客户使用需求。绿盟 Web 应用防火墙（NSFOCUS WAF）upgrade 模块存在文件上传漏洞，攻击者可通过该漏洞在服务器端写入后门，获取服务器权限，进而控制整个web服务器。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#NSFOCUS
