---
title: CSGuestbook csGuestbook.cgi setup参数代码执行漏洞
cve: ''
severity: 中危
type: Code-execution
vendor: ''
product: CSGuestbook
published: '2024-02-22'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/HFk5AffdMTOZPn5_ZFh4H8AycpqYtdQbiGzrkUyC2HDvvwn15U2mFBAO3dqoJLpbNeZ2c6fke97k7sGU0J7Q2A6CtNoUD63eUOmPaw
references:
- https://zone.ci/aliyun/ali_nonvd/279789.html
- https://cve.imfht.com/detail/CVE-2002-1750
- https://advisories.checkpoint.com/defense/advisories/public/2014/cpai-31-mar21.html/
- https://www.cnvd.org.cn/flaw/show/CNVD-2002-0716
- https://www.wafai.cn/vulnerabilities/CVE-2002-1750
---

# CSGuestbook csGuestbook.cgi setup参数代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/HFk5AffdMTOZPn5_ZFh4H8AycpqYtdQbiGzrkUyC2HDvvwn15U2mFBAO3dqoJLpbNeZ2c6fke97k7sGU0J7Q2A6CtNoUD63eUOmPaw) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：Code-execution
- **影响产品**：CSGuestbook
- **收录日期**：2024-02-22
- **PoC 状态**：Not yet public

## 描述

CGISCRIPT.NET csGuestbook 1.0的csGuestbook.cgi中存在代码执行漏洞。远程攻击者可以通过setup参数（由Perl eval函数来处理）执行任意Perl代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://zone.ci/aliyun/ali_nonvd/279789.html
- https://cve.imfht.com/detail/CVE-2002-1750
- https://advisories.checkpoint.com/defense/advisories/public/2014/cpai-31-mar21.html/
- https://www.cnvd.org.cn/flaw/show/CNVD-2002-0716
- https://www.wafai.cn/vulnerabilities/CVE-2002-1750
