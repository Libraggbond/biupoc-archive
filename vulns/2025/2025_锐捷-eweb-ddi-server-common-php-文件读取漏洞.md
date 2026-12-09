---
title: 锐捷 EWEB /ddi/server/common.php 文件读取漏洞
cve: ''
severity: 高危
type: 文件读取,AI
vendor: 锐捷
product: 锐捷EWEB
published: '2025-05-23'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/7_wWqTIaQ9i-jV3eiQp4aPtfS1ac4USxACaF-MWnr1L7L96RnXjXqPJaQWj__LcWxK9vTpdT1Bp5mRws7xc36L6bO0WGC4AC4nff8ic-sis
references:
- https://mrxn.net/jswz/ruijieweb-common-fileread.html
- https://www.ruijie.com.cn/gy/xw-aqtg/87328
- https://www.cnvd.org.cn/flaw/show/CNVD-2021-08421
- https://mrxn.net/jswz/ruijieweb-check-fileread.html
- https://peiqi.wgpsec.org/wiki/iot/%E9%94%90%E6%8D%B7/%E9%94%90%E6%8D%B7%20EG%E6%98%93%E7%BD%91%E5%85%B3%20download.php%20%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.html
- https://www.secevery.com/toBugInfo?id=1916340264257765378
---

# 锐捷 EWEB /ddi/server/common.php 文件读取漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/7_wWqTIaQ9i-jV3eiQp4aPtfS1ac4USxACaF-MWnr1L7L96RnXjXqPJaQWj__LcWxK9vTpdT1Bp5mRws7xc36L6bO0WGC4AC4nff8ic-sis) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：高危
- **漏洞类型**：文件读取,AI
- **影响产品**：锐捷EWEB
- **收录日期**：2025-05-23
- **PoC 状态**：Not yet public

## 描述

锐捷-EWEB存在认证绕过漏洞，攻击者可以通过获取服务器的认证 Cookie，利用该漏洞读取敏感文件（如 /etc/passwd），可能导致服务器信息泄露。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://mrxn.net/jswz/ruijieweb-common-fileread.html
- https://www.ruijie.com.cn/gy/xw-aqtg/87328
- https://www.cnvd.org.cn/flaw/show/CNVD-2021-08421
- https://mrxn.net/jswz/ruijieweb-check-fileread.html
- https://peiqi.wgpsec.org/wiki/iot/%E9%94%90%E6%8D%B7/%E9%94%90%E6%8D%B7%20EG%E6%98%93%E7%BD%91%E5%85%B3%20download.php%20%E4%BB%BB%E6%84%8F%E6%96%87%E4%BB%B6%E8%AF%BB%E5%8F%96%E6%BC%8F%E6%B4%9E.html
- https://www.secevery.com/toBugInfo?id=1916340264257765378
