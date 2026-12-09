---
title: OwnCloud Graphapi GetPhpInfo.php 信息泄露漏洞
cve: ''
severity: 高危
type: Info-Disclosure
vendor: owncloud
product: OwnCloud
published: '2024-05-31'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/tiVeYwr7PnqZTPSqZ67sBxaQsI5LD3kViKAaJsYy3dV332nBMlnqyakO5vau3yYErx7NJgYig-Vk8qiTSd2vBn54cILB556ntDp0_P15
references: []
---

# OwnCloud Graphapi GetPhpInfo.php 信息泄露漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/tiVeYwr7PnqZTPSqZ67sBxaQsI5LD3kViKAaJsYy3dV332nBMlnqyakO5vau3yYErx7NJgYig-Vk8qiTSd2vBn54cILB556ntDp0_P15) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：Info-Disclosure
- **影响产品**：OwnCloud
- **收录日期**：2024-05-31
- **PoC 状态**：Not yet public

## 描述

OwnCloud Graphapi存在信息泄露漏洞。此漏洞是由于GetPhpInfo.php对于接收的消息缺乏校验导致的。当访问特定 URL 时会显示 PHP 环境 (phpinfo) 的配置详细信息，这些信息包括网络服务器的所有环境变量。在容器化部署中，这些环境变量可能包括敏感数据，例如 ownCloud 管理员密码、邮件服务器凭据和许可证密钥

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
