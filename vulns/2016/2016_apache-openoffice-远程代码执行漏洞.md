---
title: Apache OpenOffice 远程代码执行漏洞
cve: ''
severity: 高危
type: 远程代码执行
vendor: apache
product: Apache OpenOffice
published: '2016-08-05'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/7wKl-XYe3gC6yVN1m6vXOy0HfXG0JW3kWU40baM1vI11TKt6D7jAPBkqXvGj66Sd2d-dCFXIAHnlClhKv62ZM_LS2bYR
references:
- https://github.com/irsl/apache-openoffice-rce-via-uno-links
- https://www.sentinelone.com/vulnerability-database/cve-2020-13958/
- https://www.h3c.com/cn/d_202304/1830813_30003_0.htm
- https://nic.seu.edu.cn/info/1047/1323.htm
- https://thehackernews.com/2019/02/hacking-libreoffice-openoffice.html
- https://www.helpnetsecurity.com/2021/09/22/cve-2021-33035/
- https://www.securityweek.com/openoffice-vulnerability-exposes-users-code-execution-attacks/
- http://www.openoffice.org/security/bulletin.html
- https://www.anquanke.com/post/id/222281
- https://app.opencve.io/cve/?product=openoffice&vendor=apache
---

# Apache OpenOffice 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/7wKl-XYe3gC6yVN1m6vXOy0HfXG0JW3kWU40baM1vI11TKt6D7jAPBkqXvGj66Sd2d-dCFXIAHnlClhKv62ZM_LS2bYR) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：远程代码执行
- **影响产品**：Apache OpenOffice
- **收录日期**：2016-08-05
- **PoC 状态**：Not yet public

## 描述

Apache OpenOffice是美国阿帕奇（Apache）软件基金会的一款开源的办公软件套件。该套件包含文本文档、电子表格、演示文稿、绘图、数据库等。Impress tool是其中的一个多媒体演示工具。 Apache OOo 4.1.2及之前的版本的Impress工具存在安全漏洞。远程攻击者可借助ODP或OTP文件中的MetaActions利用该漏洞造成拒绝服务（越边界读取或写入）或执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/irsl/apache-openoffice-rce-via-uno-links
- https://www.sentinelone.com/vulnerability-database/cve-2020-13958/
- https://www.h3c.com/cn/d_202304/1830813_30003_0.htm
- https://nic.seu.edu.cn/info/1047/1323.htm
- https://thehackernews.com/2019/02/hacking-libreoffice-openoffice.html
- https://www.helpnetsecurity.com/2021/09/22/cve-2021-33035/
- https://www.securityweek.com/openoffice-vulnerability-exposes-users-code-execution-attacks/
- http://www.openoffice.org/security/bulletin.html
- https://www.anquanke.com/post/id/222281
- https://app.opencve.io/cve/?product=openoffice&vendor=apache
