---
title: TrueCMS任意文件上传漏洞
cve: ''
severity: 严重
type: 文件上传
vendor: ''
product: TrueCMS
published: '2024-12-06'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/CwWQ_IvgID06whr-dmiH0vYcorzDc9i1OBOcUsRezLOGt-B_H48b08Ly500QvPsdB76mXxVoUv1e7A
references:
- https://www.secevery.com/toBugInfo?id=1864926476250169346
- https://zone.ci/aliyun/ali_nonvd/257085.html
- https://avd.aliyun.com/detail?id=AVD-02021-0067
- https://github.com/zan8in/wy876-POC
- https://qkl.seebug.org/category/upload-files
- https://www.saury.net/poc-navigation
- https://avd.aliyun.com/detail?id=AVD-2022-29624
---

# TrueCMS任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/CwWQ_IvgID06whr-dmiH0vYcorzDc9i1OBOcUsRezLOGt-B_H48b08Ly500QvPsdB76mXxVoUv1e7A) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传
- **影响产品**：TrueCMS
- **收录日期**：2024-12-06
- **PoC 状态**：Not yet public

## 描述

文件上传漏洞发生在应用程序允许用户上传文件的功能中，如果上传功能未能正确地验证和限制上传文件的类型和内容，攻击者可能利用此漏洞上传恶意文件，如包含可执行代码的脚本文件，从而在服务器上执行任意命令，控制或破坏系统。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.secevery.com/toBugInfo?id=1864926476250169346
- https://zone.ci/aliyun/ali_nonvd/257085.html
- https://avd.aliyun.com/detail?id=AVD-02021-0067
- https://github.com/zan8in/wy876-POC
- https://qkl.seebug.org/category/upload-files
- https://www.saury.net/poc-navigation
- https://avd.aliyun.com/detail?id=AVD-2022-29624
