---
title: 顺景ERP TMScmQuote/GetFile 任意文件读取漏洞
cve: ''
severity: 中危
type: 任意文件读取
vendor: ''
product: 顺景ERP
published: '2024-12-02'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/DtBOFHFv8cxZTma9nrLbGVXA2Jxg1r_gQMG1Xk4ndS1n4spyeZL4B7xqzxqS1qtQzYvYo2-Y1Wb42u7lsldePrj9gdJmri8eUPwxvP6FrrQ
references:
- https://blog.csdn.net/qq_41904294/article/details/144240111
- https://github.com/DarkZ8854/ppp2/blob/main/wpoc/%E9%A1%BA%E6%99%AFERP/%E9%A1%BA%E6%99%AFERP%E7%B3%BB%E7%BB%9FFullGuidFileName%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://www.ddpoc.com/DVB-2024-8533.html
- https://cn-sec.com/archives/3852565.html
- https://blog.csdn.net/xc_214/article/details/144074623
- https://www.secevery.com/toBugInfo?id=1859898336209584130
- https://cn-sec.com/archives/tag/%E9%A1%BA%E6%99%AFerp
---

# 顺景ERP TMScmQuote/GetFile 任意文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/DtBOFHFv8cxZTma9nrLbGVXA2Jxg1r_gQMG1Xk4ndS1n4spyeZL4B7xqzxqS1qtQzYvYo2-Y1Wb42u7lsldePrj9gdJmri8eUPwxvP6FrrQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：任意文件读取
- **影响产品**：顺景ERP
- **收录日期**：2024-12-02
- **PoC 状态**：Not yet public

## 描述

顺景ERP管理系统是面向制造企业以智能制造与精益管理为核心的一体化管理软件。顺景ERPTMScmQuote/GetFile接口处存在任意文件读取漏洞，攻击者可通过该漏洞读取系统重要文件（如数据库配置文件、系统配置文件）、数据库配置文件等等，导致网站处于极度不安全状态。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://blog.csdn.net/qq_41904294/article/details/144240111
- https://github.com/DarkZ8854/ppp2/blob/main/wpoc/%E9%A1%BA%E6%99%AFERP/%E9%A1%BA%E6%99%AFERP%E7%B3%BB%E7%BB%9FFullGuidFileName%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.md
- https://www.ddpoc.com/DVB-2024-8533.html
- https://cn-sec.com/archives/3852565.html
- https://blog.csdn.net/xc_214/article/details/144074623
- https://www.secevery.com/toBugInfo?id=1859898336209584130
- https://cn-sec.com/archives/tag/%E9%A1%BA%E6%99%AFerp
