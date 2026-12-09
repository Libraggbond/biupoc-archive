---
title: Jetbox CMS 'webfiles/'任意文件上传漏洞
cve: ''
severity: 中危
type: 远程代码执行
vendor: ''
product: Jetbox CMS
published: '2007-05-17'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/bR0l9WJDAno3IDzeonIt8g7H7sKP6V6LxCgvBjrC7PftY0vZiQXRLm5z2o61Ch3ae_9YSbAIt11pFqIyPkAG3aMULyQJ2Up1mQ
references:
- https://nvd.nist.gov/vuln/detail/CVE-2007-2733
- https://cve.imfht.com/detail/CVE-2007-2733
- https://cve.imfht.com/detail/CVE-2007-2733?lang=en
- https://cxsecurity.com/cveproduct/7378/jetbox_cms/
- https://echelongraph.io/pulse/CVE-2007-2733
---

# Jetbox CMS 'webfiles/'任意文件上传漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/bR0l9WJDAno3IDzeonIt8g7H7sKP6V6LxCgvBjrC7PftY0vZiQXRLm5z2o61Ch3ae_9YSbAIt11pFqIyPkAG3aMULyQJ2Up1mQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：远程代码执行
- **影响产品**：Jetbox CMS
- **收录日期**：2007-05-17
- **PoC 状态**：Not yet public

## 描述

Jetbox CMS中存在未限制文件上传漏洞。拥有作者特权的远程认证用户可以借助未明向量，上传任意脚本。这些未明向量可在webfiles/中被访问。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://nvd.nist.gov/vuln/detail/CVE-2007-2733
- https://cve.imfht.com/detail/CVE-2007-2733
- https://cve.imfht.com/detail/CVE-2007-2733?lang=en
- https://cxsecurity.com/cveproduct/7378/jetbox_cms/
- https://echelongraph.io/pulse/CVE-2007-2733
