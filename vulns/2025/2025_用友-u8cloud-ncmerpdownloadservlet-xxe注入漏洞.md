---
title: 用友 U8Cloud NCMERPDownloadServlet XXE注入漏洞
cve: ''
severity: 中危
type: XXE
vendor: 用友
product: 用友U8+
published: '2025-01-07 18:42:39'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/Lx7LAUTwwQ4qbgzUodJmMAxSC0n0WrH6J5p_Zu6uE88q9khlSR5I5m7BdoxyOIlfH-v94PpMyY6wQjjIJ15USUz0N4Rfe93bGdFM83M
references:
- https://github.com/Sec-Fork/POC-20250106/blob/main/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8-Cloud%E7%B3%BB%E7%BB%9FXChangeServlet%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8XXE%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/qq_36618918/article/details/135402449
- https://www.cnvd.org.cn/flaw/show/CNVD-2025-00733
- https://github.com/novysodope/fupo_for_yonyou
- https://blog.csdn.net/qq_36618918/article/details/135462664
- https://developer.aliyun.com/article/1338240
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8-Cloud-smartweb2.showRPCLoadingTip.d%E5%AD%98%E5%9C%A8XXE%E6%BC%8F%E6%B4%9E.md
---

# 用友 U8Cloud NCMERPDownloadServlet XXE注入漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/Lx7LAUTwwQ4qbgzUodJmMAxSC0n0WrH6J5p_Zu6uE88q9khlSR5I5m7BdoxyOIlfH-v94PpMyY6wQjjIJ15USUz0N4Rfe93bGdFM83M) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：XXE
- **影响产品**：用友U8+
- **收录日期**：2025-01-07 18:42:39
- **PoC 状态**：Not yet public

## 描述

XXE漏洞，即XML外部实体注入漏洞，是由于应用程序处理XML输入时，未正确配置或过滤外部实体引用导致的安全漏洞。攻击者可以通过构造恶意XML数据，导致服务器端信息泄露、拒绝服务攻击、远程代码执行等严重后果。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://github.com/Sec-Fork/POC-20250106/blob/main/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8-Cloud%E7%B3%BB%E7%BB%9FXChangeServlet%E6%8E%A5%E5%8F%A3%E5%AD%98%E5%9C%A8XXE%E6%BC%8F%E6%B4%9E.md
- https://blog.csdn.net/qq_36618918/article/details/135402449
- https://www.cnvd.org.cn/flaw/show/CNVD-2025-00733
- https://github.com/novysodope/fupo_for_yonyou
- https://blog.csdn.net/qq_36618918/article/details/135462664
- https://developer.aliyun.com/article/1338240
- https://github.com/eeeeeeeeee-code/POC/blob/main/wpoc/%E7%94%A8%E5%8F%8BOA/%E7%94%A8%E5%8F%8BU8-Cloud-smartweb2.showRPCLoadingTip.d%E5%AD%98%E5%9C%A8XXE%E6%BC%8F%E6%B4%9E.md
