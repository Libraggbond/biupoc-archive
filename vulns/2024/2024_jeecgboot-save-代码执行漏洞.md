---
title: JeecgBoot /save 代码执行漏洞
cve: ''
severity: 严重
type: 代码执行
vendor: jeecg
product: JeecgBoot
published: '2024-10-12'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/xP_6x2n3fc06v_EmS5kw4n4ifmSNoMahd_pO0CYLdJcKzewYndvy3ZSF5FQnzD9FnmEKtahfvVlxhcc
references: []
---

# JeecgBoot /save 代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/xP_6x2n3fc06v_EmS5kw4n4ifmSNoMahd_pO0CYLdJcKzewYndvy3ZSF5FQnzD9FnmEKtahfvVlxhcc) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：代码执行
- **影响产品**：JeecgBoot
- **收录日期**：2024-10-12
- **PoC 状态**：Not yet public

## 描述

Jeecg&nbsp;&nbsp;Boot是一款基于代码生成器的开源企业级快速开发平台，专注于开发后台管理系统、企业信息管理系统（MIS）等应用。它提供了一系列工具和模板，帮助开发者快速构建和部署现代化的 Web 应用程序。JeecgBoot 存在权限绕过漏洞，未经身份验证的远程攻击者可构造jmLink、sharetoken参数或JmReport-Share-Token请求头绕过权限认证访问后台接口，进一步深入利用可实现远程代码执行、木马植入，导致服务器失陷等问题。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
