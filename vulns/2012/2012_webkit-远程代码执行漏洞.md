---
title: WebKit 远程代码执行漏洞
cve: ''
severity: 中危
type: 未授权访问
vendor: ''
product: WebKit
published: '2012-11-04'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/x2DihyO7ZyC3bdTVNmHUzc8Z1tU1xgHYln1tN9gWzXFYPqoOhZFyVcXF0uqPVEblW2hCw_7nwlBDHQ
references:
- https://www.secrss.com/articles/56520
- https://nic.seu.edu.cn/info/1047/1337.htm
- https://qkl.seebug.org/vuldb/ssvid-61195
- https://github.com/slowmistio/Issue-198327
- https://www.secrss.com/articles/63111
- https://nvd.nist.gov/vuln/detail/cve-2016-4657
- https://www.securityweek.com/webkit-vulnerabilities-allow-remote-code-execution-malicious-websites/
- https://blog.csdn.net/weixin_42376192/article/details/160577800
- https://www.ithome.com/0/925/666.htm
- https://github.com/wh1te4ever/WebKit-Bug-256172
- https://app.opencve.io/cve/?product=webkit&vendor=apple
- https://socprime.com/blog/cve-2025-14174-vulnerability/
---

# WebKit 远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/x2DihyO7ZyC3bdTVNmHUzc8Z1tU1xgHYln1tN9gWzXFYPqoOhZFyVcXF0uqPVEblW2hCw_7nwlBDHQ) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：中危
- **漏洞类型**：未授权访问
- **影响产品**：WebKit
- **收录日期**：2012-11-04
- **PoC 状态**：Not yet public

## 描述

WebKit是KDE、苹果（Apple）、谷歌（Google）等公司共同开发的一套开源Web浏览器引擎，目前被Apple Safari及Google Chrome等浏览器使用。 Apple iOS 6.0.1之前版本和Safari 6.0.2之前版本中的WebKit中存在竞争条件漏洞。远程攻击者利用该漏洞通过包含JavaScript数组的向量，执行任意代码或导致拒绝服务（应用程序崩溃）。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.secrss.com/articles/56520
- https://nic.seu.edu.cn/info/1047/1337.htm
- https://qkl.seebug.org/vuldb/ssvid-61195
- https://github.com/slowmistio/Issue-198327
- https://www.secrss.com/articles/63111
- https://nvd.nist.gov/vuln/detail/cve-2016-4657
- https://www.securityweek.com/webkit-vulnerabilities-allow-remote-code-execution-malicious-websites/
- https://blog.csdn.net/weixin_42376192/article/details/160577800
- https://www.ithome.com/0/925/666.htm
- https://github.com/wh1te4ever/WebKit-Bug-256172
- https://app.opencve.io/cve/?product=webkit&vendor=apple
- https://socprime.com/blog/cve-2025-14174-vulnerability/
