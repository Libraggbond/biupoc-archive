---
title: Adobe Shockwave Player多个远程代码执行漏洞
cve: ''
severity: 严重
type: 缓冲区溢出
vendor: adobe
product: Adobe Shockwave Player
published: '2010-05-14'
poc: Not yet public
language: ''
source: ''
biupoc_url: https://poc.biu.life/ti/rvup3phHtzgiBjyxW7G4rbhMOR3tluyFc97iasoBkSblTMypqn-ZxZC6jTamfM5RSe0oF14oppOzlCi689OLJn7X2dwefJ0EZJ26BjK0dg
references:
- https://www.hkcert.org/tc/security-bulletin/adobe-shockwave-player-multiple-code-execution-vulnerabilities
- https://www.cnvd.org.cn/flaw/show/CNVD-2010-1670
- https://helpx.adobe.com/security/products/shockwave/apsb15-22.html
- https://www.tenable.com/plugins/nessus/85882
- https://zone.ci/aliyun/ali_nvd/215402.html
- https://www.cert.org.cn/UserFiles/File/2010CNVD33.pdf
- https://www.hkcert.org/tc/security-bulletin/adobe-shockwave-player-multiple-vulnerabilities-10
- https://mycert.org.my/portal/advisory?id=MA-269.022011
- https://www.tenable.com/plugins/nessus/84764
- https://nvd.nist.gov/vuln/detail/CVE-2012-5273
---

# Adobe Shockwave Player多个远程代码执行漏洞

> 数据来源：[BiuPoC](https://poc.biu.life/ti/rvup3phHtzgiBjyxW7G4rbhMOR3tluyFc97iasoBkSblTMypqn-ZxZC6jTamfM5RSe0oF14oppOzlCi689OLJn7X2dwefJ0EZJ26BjK0dg) ｜ 归档时间：2026-12-09
> 仅用于安全研究与授权测试，请勿用于未授权访问。

## 概要

- **危害等级**：严重
- **漏洞类型**：缓冲区溢出
- **影响产品**：Adobe Shockwave Player
- **收录日期**：2010-05-14
- **PoC 状态**：Not yet public

## 描述

Adobe Shockwave Player是美国奥多比（Adobe）公司的一款多媒体播放器产品，它能够将Adobe Director（一款多媒体制作软件）制作的应用程序发布到互联网上，安装有Shockwave插件的浏览器可对其进行浏览。 Adobe Shockwave Player存在漏洞，攻击者可以通过未明向量引发拒绝服务(内存破坏)，或可执行任意代码。

## PoC

> 该条目在 BiuPoC 上暂无公开 PoC。


## 参考链接

- https://www.hkcert.org/tc/security-bulletin/adobe-shockwave-player-multiple-code-execution-vulnerabilities
- https://www.cnvd.org.cn/flaw/show/CNVD-2010-1670
- https://helpx.adobe.com/security/products/shockwave/apsb15-22.html
- https://www.tenable.com/plugins/nessus/85882
- https://zone.ci/aliyun/ali_nvd/215402.html
- https://www.cert.org.cn/UserFiles/File/2010CNVD33.pdf
- https://www.hkcert.org/tc/security-bulletin/adobe-shockwave-player-multiple-vulnerabilities-10
- https://mycert.org.my/portal/advisory?id=MA-269.022011
- https://www.tenable.com/plugins/nessus/84764
- https://nvd.nist.gov/vuln/detail/CVE-2012-5273
