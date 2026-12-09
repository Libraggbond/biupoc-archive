---
title: 用友CRM客户关系管理系统 import.php 任意文件上传漏洞
cve: ''
severity: 严重
type: 文件上传
vendor: 用友
product: 用友CRM客户关系管理系统
published: '2024-07-19'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Tk0v-DN-KMRYvPbvnPqA3Dqn-iggZpzR92WCopmbiAOsPgXt-OtjGgJ2Jhq5NR7D_HOwgEnlh4HEqlh9Q_0vVqvbKmT8U3hZ8SGPZA__9mSUD7Cl4ocJAvQW-pPRiyeG
references: []
---

# 用友CRM客户关系管理系统 import.php 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Tk0v-DN-KMRYvPbvnPqA3Dqn-iggZpzR92WCopmbiAOsPgXt-OtjGgJ2Jhq5NR7D_HOwgEnlh4HEqlh9Q_0vVqvbKmT8U3hZ8SGPZA__9mSUD7Cl4ocJAvQW-pPRiyeG) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传
- **影响产品**：用友CRM客户关系管理系统
- **收录日期**：2024-07-19
- **PoC 状态**：Not yet public

## 描述

用友U8CRM系统中的import.php文件上传功能存在严重的安全漏洞。由于该功能缺乏有效的权限控制和文件类型验证，攻击者可以在未授权的情况下上传任意文件。攻击者通过发送特制的POST请求，利用这个漏洞上传包含恶意代码的文件，从而在服务器上执行任意代码，导致系统被攻陷。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
