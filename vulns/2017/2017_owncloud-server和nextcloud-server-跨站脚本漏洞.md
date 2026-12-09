---
title: ownCloud Server和Nextcloud Server 跨站脚本漏洞
cve: ''
severity: 中危
type: XSS
vendor: ''
product: ownCloud Server
published: '2017-03-28'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/qcWYz0nKtv1e4USGQY92ITOMcB9qPAXf09xkFvl_ExycEYDIVLqlswZsXvnQUbYwbAvKji6F4kSOGob_0NrxMlw7I2Na5Q
references: []
---

# ownCloud Server和Nextcloud Server 跨站脚本漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/qcWYz0nKtv1e4USGQY92ITOMcB9qPAXf09xkFvl_ExycEYDIVLqlswZsXvnQUbYwbAvKji6F4kSOGob_0NrxMlw7I2Na5Q) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XSS
- **影响产品**：ownCloud Server
- **收录日期**：2017-03-28
- **PoC 状态**：Not yet public

## 描述

ownCloud是德国ownCloud公司的一套免费且开源的个人云存储解决方案。Nextcloud是一套开源的自托管文件同步和共享的通信应用平台。ownCloud Server和Nextcloud Server都是其中的一个服务器版。 Nextcloud Server和ownCloud Server中的Gallery应用程序存在跨站脚本漏洞，该漏洞源于程序没有过滤来自Nextcloud/ownCloud服务器的异常信息。远程攻击者可利用该漏洞注入任意的Web脚本或HTML。以下产品和版本受到影响：Nextcloud Server 10.0.1之前的版本；ownCloud Server 9.0.6之前的版本，9.1.2之前的版本。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- 无
