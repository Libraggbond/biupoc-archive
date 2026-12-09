---
title: App托管服务分发平台 /source/pack/upload/2upload/index-uplog.php 任意文件上传漏洞
cve: ''
severity: 严重
type: 文件上传,后门
vendor: ''
product: App托管服务分发平台
published: '2024-06-28'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/7J8KGOzYBJN4JUYIz-wHcEjiHu1-JZ56jYd3aa1aTOHCwpj-U1GgCXzLMgRkaenr_meVcbU_42i9Pd4vNAIcW0QT-0FZ7jaeOCh5MUJMnDwZsxx3LhetV10chJHQPid9ZG6Vs7MxE7FpZUhxhtQR4BuySxIw
references:
- https://gobysec.net/updates#App
---

# App托管服务分发平台 /source/pack/upload/2upload/index-uplog.php 任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/7J8KGOzYBJN4JUYIz-wHcEjiHu1-JZ56jYd3aa1aTOHCwpj-U1GgCXzLMgRkaenr_meVcbU_42i9Pd4vNAIcW0QT-0FZ7jaeOCh5MUJMnDwZsxx3LhetV10chJHQPid9ZG6Vs7MxE7FpZUhxhtQR4BuySxIw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传,后门
- **影响产品**：App托管服务分发平台
- **收录日期**：2024-06-28
- **PoC 状态**：Not yet public

## 描述

App托管服务分发平台是一个为开发者提供应用程序托管、分发和推广服务的平台。开发者可以将自己开发的应用程序上传到平台上，平台会对上传的应用程序进行审核，确保应用的质量和安全性。平台会根据开发者的要求，将应用分发到不同的应用市场、社交网络、广告平台等渠道上，扩大应用的曝光范围。App托管服务分发平台 index-uplog.php 接口处存在任意文件上传漏洞，未经身份验证的远程攻击者可利用此漏洞上传webshell致服务器，执行任意代码，从而获取服务器权限。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://gobysec.net/updates#App
