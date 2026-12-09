---
title: Mozilla Firefox/Thunderbird/SeaMonkey TreeSelection悬停指针远程代码执行漏洞
cve: ''
severity: 严重
type: 整数溢出
vendor: ''
product: Mozilla Firefox
published: '2010-07-31'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/SVH6fW2u0Iqm5TzSYRSztVtribKKrWeAX3HyH-CTu5LAIw5aKPmtM3itdfWQgHu409JJLz8vrzMFpnNOF45YaqSu5KqWCMQpf-K5ZfR7OH5R2fAYepMfHd0iXgkboGtcFEch2VFjVhr2EWxcGiGj9z7a
references:
- https://www.mozilla.org/en-US/security/advisories/mfsa2010-40/
- https://www.mozilla.org/en-US/security/advisories/mfsa2010-17/
- https://bugzilla.mozilla.org/show_bug.cgi?id=576075
- https://cve.imfht.com/detail/CVE-2010-2753?lang=en
- https://www.hkcert.org/tc/security-bulletin/mozilla-firefox-thunderbird-seamonkey-multiple-vulnerabilities-3
- https://exchange.xforce.ibmcloud.com/vulnerabilities/57392
---

# Mozilla Firefox/Thunderbird/SeaMonkey TreeSelection悬停指针远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/SVH6fW2u0Iqm5TzSYRSztVtribKKrWeAX3HyH-CTu5LAIw5aKPmtM3itdfWQgHu409JJLz8vrzMFpnNOF45YaqSu5KqWCMQpf-K5ZfR7OH5R2fAYepMfHd0iXgkboGtcFEch2VFjVhr2EWxcGiGj9z7a) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：整数溢出
- **影响产品**：Mozilla Firefox
- **收录日期**：2010-07-31
- **PoC 状态**：Not yet public

## 描述

Mozilla Firefox是美国Mozilla基金会开发的一款开源Web浏览器。Thunderbird是美国Mozilla基金会开发的从Mozilla Application Suite独立出来的电子邮件客户端软件，支持IMAP、POP邮件协议以及HTML邮件格式。Mozilla SeaMonkey是美国Mozilla基金会开发的一个免费、开源以及跨平台的网络套装软件。 Mozilla Firefox 3.5.11之前的3.5.x版本和3.6.7之前的3.6.x版本，Thunderbird 3.0.6之前的3.0.x版本和3.1.1之前的3.1.x版本以及SeaMonkey 2.0.6之前版本在处理XUL树元素的selection属性时存在整数溢出漏洞。如果新的选择大小足够大，计算选择长度所使用的的整数就可能被溢出，导致选择了无效的范围。之后在对无效范围调用adjustSelection时，会删除范围，留下了对该范围的悬停引用。远程攻击者可以利用这个野指针调用已删除的内存，导致执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.mozilla.org/en-US/security/advisories/mfsa2010-40/
- https://www.mozilla.org/en-US/security/advisories/mfsa2010-17/
- https://bugzilla.mozilla.org/show_bug.cgi?id=576075
- https://cve.imfht.com/detail/CVE-2010-2753?lang=en
- https://www.hkcert.org/tc/security-bulletin/mozilla-firefox-thunderbird-seamonkey-multiple-vulnerabilities-3
- https://exchange.xforce.ibmcloud.com/vulnerabilities/57392
