---
title: OwnCloud Server和Nextcloud Server 跨站脚本漏洞
cve: ''
severity: 中危
type: XSS
vendor: ''
product: Nextcloud
published: '2016-09-18'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/6HfvI2m8M1MckBwwTmRdEbK2y4h9GjaV5CQ9Kfp8Fm_0gJtpSKUlxdXXRs1Cnb6l49LHZIBvXjchtZ0czOZuwb8PyVB4TA
references: []
---

# OwnCloud Server和Nextcloud Server 跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/6HfvI2m8M1MckBwwTmRdEbK2y4h9GjaV5CQ9Kfp8Fm_0gJtpSKUlxdXXRs1Cnb6l49LHZIBvXjchtZ0czOZuwb8PyVB4TA) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XSS
- **影响产品**：Nextcloud
- **收录日期**：2016-09-18
- **PoC 状态**：Not yet public

## 描述

ownCloud是德国ownCloud公司的一套免费且开源的个人云存储解决方案。Nextcloud是一套开源的自托管文件同步和共享的通信应用平台。ownCloud Server和Nextcloud Server都是其中的一个服务器版。 OwnCloud Server 9.0.4之前的版本和Nextcloud Server 9.0.52之前的版本中的gallery应用程序中的share.js文件存在跨站脚本漏洞。远程攻击者可借助特制的目录名利用该漏洞注入任意Web脚本或HTML。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
