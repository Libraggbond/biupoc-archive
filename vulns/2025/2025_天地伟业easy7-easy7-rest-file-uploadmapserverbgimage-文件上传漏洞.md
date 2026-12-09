---
title: 天地伟业Easy7 /Easy7/rest/file/uploadMapServerBgImage 文件上传漏洞
cve: ''
severity: 严重
type: 文件上传
vendor: 天地伟业
product: 天地伟业Easy7
published: '2025-11-07'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/dphCSzyFAsWQzb2P6pKYByz2lutOdCcGdOqAKp5Rhar15ynUIUIGSOwveEo0km3z_ISljcYA8CWfNhddyvXu_rzlK_QnHViiqzGTHNt5uec9sg-qpPVWb9_A4G77dSx09CmYpg
references:
- https://mrxn.net/jswz/easy7-file-uploadMapServerBgImage-rce.html
- https://www.gm7.org/archives/14915
- https://cn-sec.com/archives/4714568.html
- https://mrxn.net/jswz/easy7-file-uploadCheckImg-rce.html
- https://www.ddpoc.com/DVB-2024-6710.html
- https://www.gm7.org/archives/47277
- https://mrxn.net/
---

# 天地伟业Easy7 /Easy7/rest/file/uploadMapServerBgImage 文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/dphCSzyFAsWQzb2P6pKYByz2lutOdCcGdOqAKp5Rhar15ynUIUIGSOwveEo0km3z_ISljcYA8CWfNhddyvXu_rzlK_QnHViiqzGTHNt5uec9sg-qpPVWb9_A4G77dSx09CmYpg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：文件上传
- **影响产品**：天地伟业Easy7
- **收录日期**：2025-11-07
- **PoC 状态**：Not yet public

## 描述

天地伟业Easy7 是一款视频监控管理平台。该漏洞存在于文件上传功能中，攻击者可以通过上传特制的 JSP 文件，执行恶意代码，从而实现远程命令执行（RCE）。此漏洞可能导致服务器被完全控制，敏感信息泄露以及其他严重后果。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/easy7-file-uploadMapServerBgImage-rce.html
- https://www.gm7.org/archives/14915
- https://cn-sec.com/archives/4714568.html
- https://mrxn.net/jswz/easy7-file-uploadCheckImg-rce.html
- https://www.ddpoc.com/DVB-2024-6710.html
- https://www.gm7.org/archives/47277
- https://mrxn.net/
