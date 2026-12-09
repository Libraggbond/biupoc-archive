---
title: RaidenMAILD邮件服务器 webeditor 存在任意文件读取漏洞
cve: ''
severity: 高危
type: 任意文件读取
vendor: ''
product: RaidenMAILD
published: '2024-04-26'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/fQhszH8_knT0jUKFo6iiZrZGFUPTdKeS2Qi4guzHyun6d7JD9-iSOlZbvRxMMhXwlc4SDLdwuVnFfbXyG7YpSBIRx9fomusQSU5p50IUvjbXx6BA3hdW3Wc7YMs_3w
references:
- https://www.ddpoc.com/DVB-2024-6917.html
---

# RaidenMAILD邮件服务器 webeditor 存在任意文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/fQhszH8_knT0jUKFo6iiZrZGFUPTdKeS2Qi4guzHyun6d7JD9-iSOlZbvRxMMhXwlc4SDLdwuVnFfbXyG7YpSBIRx9fomusQSU5p50IUvjbXx6BA3hdW3Wc7YMs_3w) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：任意文件读取
- **影响产品**：RaidenMAILD
- **收录日期**：2024-04-26
- **PoC 状态**：Not yet public

## 描述

RaidenMAILD邮件服务器是一个基于Windows服务平台的电子邮件伺服器软件，它支持SMTP/POP3/Webmail等功能。Raden MAILDMail Server v.4.9.4及以前版本中存在任意文件读取漏洞，允许远程攻击者通过/webeditor/组件获取敏感信息

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.ddpoc.com/DVB-2024-6917.html
